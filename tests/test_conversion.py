import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from lonely_switch_save_bridge import (  # noqa: E402
    REQUIRED_FILES, SOURCE_TITLE_ID, ConversionError,
    build_conversion, read_fritchii_source, read_jksv_template,
)


class ConversionTests(unittest.TestCase):
    def make_inputs(self, root):
        source_zip = root / "source.zip"
        template_zip = root / "template.zip"
        payload = {name: b"TEST:" + name.encode() for name in REQUIRED_FILES}
        with zipfile.ZipFile(source_zip, "w") as archive:
            prefix = "profile/" + SOURCE_TITLE_ID + "/"
            for name, data in payload.items():
                archive.writestr(prefix + name, data)
        meta = b"JKSV" + bytes(range(32))
        with zipfile.ZipFile(template_zip, "w") as archive:
            for name in REQUIRED_FILES:
                archive.writestr("reference/" + name, b"blank")
            archive.writestr("reference/.nx_save_meta.bin", meta)
        return source_zip, template_zip, payload, meta

    def test_builds_folder_and_zip(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source_zip, template_zip, payload, meta = self.make_inputs(root)
            source = read_fritchii_source(source_zip)
            reference = read_jksv_template(template_zip)
            folder, archive, report = build_conversion(source, reference, root / "out", "Pokopia-Test")
            self.assertEqual((folder / ".nx_save_meta.bin").read_bytes(), meta)
            for name, data in payload.items():
                self.assertEqual((folder / name).read_bytes(), data)
            with zipfile.ZipFile(archive) as zipped:
                self.assertEqual(zipped.read(".nx_save_meta.bin"), meta)
                for name, data in payload.items():
                    self.assertEqual(zipped.read(name), data)
            self.assertTrue(report.exists())

    def test_rejects_missing_meta(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.zip"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("B00/CMNDAT.BIN", b"x")
            with self.assertRaises(ConversionError):
                read_jksv_template(path)

    def test_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source_zip, template_zip, _, _ = self.make_inputs(root)
            source = read_fritchii_source(source_zip)
            reference = read_jksv_template(template_zip)
            build_conversion(source, reference, root / "out", "Same")
            with self.assertRaises(ConversionError):
                build_conversion(source, reference, root / "out", "Same")


if __name__ == "__main__":
    unittest.main()
