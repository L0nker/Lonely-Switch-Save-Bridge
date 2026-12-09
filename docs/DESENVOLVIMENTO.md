# Desenvolvimento

## Ambiente

- Python 3.10+
- Tkinter para a interface gráfica
- Nenhuma dependência Python de terceiros

## Executar

\`\`\`bash
python lonely_switch_save_bridge.py
\`\`\`

No Linux, se Tkinter estiver ausente, instale-o pela distribuição, por exemplo: sudo apt install python3-tk.

## Testar

\`\`\`bash
python -m unittest discover -s tests -v
python -m compileall -q lonely_switch_save_bridge.py tests
\`\`\`

O módulo principal contém leitura segura de ZIPs e pastas, detecção automática da raiz do save por correspondência de caminhos, seleção dos metadados JKSV de referência, criação do pacote de destino, relatório SHA-256 e interface Tkinter.

O app não possui catálogo fixo de jogos. Cada transferência usa os arquivos reais fornecidos pelo usuário e exige uma estrutura suficientemente correspondente entre o save exportado do Switch 2 e o backup JKSV de referência do Switch 1.
