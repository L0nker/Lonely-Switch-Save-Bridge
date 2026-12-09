# Desenvolvimento

## Ambiente

- Python 3.10+
- Tkinter para a interface gráfica
- PyInstaller para gerar executáveis independentes
- Nenhuma dependência Python de terceiros em tempo de execução

## Executar pelo código-fonte

\`\`\`bash
python lonely_switch_save_bridge.py
\`\`\`

No Linux, se Tkinter estiver ausente, instale-o pela distribuição, por exemplo: sudo apt install python3-tk.

## Gerar executável localmente

Instale o empacotador no ambiente de desenvolvimento:

\`\`\`bash
python -m pip install pyinstaller
\`\`\`

Windows:

\`\`\`powershell
pyinstaller --noconfirm --clean --onefile --windowed --name LonelySwitchSaveBridge lonely_switch_save_bridge.py
\`\`\`

Linux (gera uma pasta portátil; para o AppImage final, use o workflow do GitHub Actions):

\`\`\`bash
pyinstaller --noconfirm --clean --windowed --name LonelySwitchSaveBridge lonely_switch_save_bridge.py
\`\`\`

Os arquivos são gerados na pasta \`dist/\`. O build precisa ser feito no sistema operacional de destino: PyInstaller não é um compilador cross-platform.

## Testar

\`\`\`bash
python -m unittest discover -s tests -v
python -m compileall -q lonely_switch_save_bridge.py tests
\`\`\`

O módulo principal contém leitura segura de ZIPs e pastas, detecção automática da raiz do save por correspondência de caminhos, seleção dos metadados JKSV de referência, criação do pacote de destino, relatório SHA-256 e interface Tkinter.

O app não possui catálogo fixo de jogos. Cada transferência usa os arquivos reais fornecidos pelo usuário e exige uma estrutura suficientemente correspondente entre o save exportado do Switch 2 e o backup JKSV de referência do Switch 1.
