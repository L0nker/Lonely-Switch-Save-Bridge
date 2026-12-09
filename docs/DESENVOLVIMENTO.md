# Desenvolvimento

## Ambiente

- Python 3.10+
- Tkinter para a interface gráfica
- Nenhuma dependência Python de terceiros

## Executar

```bash
python lonely_switch_save_bridge.py
```

No Linux, se Tkinter estiver ausente, instale-o pela distribuição, por exemplo `sudo apt install python3-tk`.

## Testar

```bash
python -m unittest discover -s tests -v
python -m compileall -q lonely_switch_save_bridge.py tests
```

O módulo principal contém leitura e validação dos arquivos, seleção do metadado de referência, criação do pacote JKSV, relatório SHA-256 e interface Tkinter.
