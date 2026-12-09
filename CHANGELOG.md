# Changelog

Todas as mudanças relevantes serão documentadas aqui.

## [1.0.0] - 2026-12-09

### Adicionado
- Interface gráfica em português para Windows e Linux.
- Leitura de save de Pokopia exportado pelo Fritchii em ZIP ou pasta.
- Validação dos sete arquivos B00/G00/S00 esperados.
- Leitura de `.nx_save_meta.bin` de um backup JKSV de referência.
- Geração de backup JKSV em pasta e ZIP.
- Relatório de integridade SHA-256.
- Testes automatizados e CI para GitHub Actions.

### Segurança
- Validação de integridade de ZIP e limites de tamanho/entradas.
- Leitura restrita aos caminhos esperados.
- Proteção contra sobrescrita de resultados existentes.
