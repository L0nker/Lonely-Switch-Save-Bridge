# Changelog

## [1.2.0] - 2026-12-09

### Alterado
- Pasta de saída padrão definida como Downloads.
- Seleção de save agora pergunta explicitamente se a origem é um arquivo ZIP ou uma pasta, com opção para cancelar.
- Geração simplificada para produzir somente um arquivo ZIP, com os metadados JKSV e os arquivos do save diretamente na raiz.
- Removida a geração de pasta extraída e de relatório separado.

### Testes
- Atualizados os testes para validar a estrutura interna do ZIP e a ausência de saídas adicionais.

Todas as mudanças relevantes serão documentadas aqui.

## [1.1.0] - 2026-12-09

### Adicionado
- Fluxo genérico de transferência Switch 2 → Switch 1, sem seleção manual de jogo.
- Leitura de saves de origem em ZIP ou pasta, sem dependência do formato de exportação do Fritchii.
- Detecção automática da raiz do save por correspondência de caminhos com o backup de referência JKSV.
- Inferência da pasta de destino pelo local do backup JKSV do Switch 1.
- Relatório SHA-256 para todos os arquivos copiados.
- Testes com estrutura de save genérica e nomes de arquivos não específicos de Pokopia.

### Segurança
- Validação de caminhos ZIP, rejeição de links simbólicos e detecção de saves ambíguos.
- Exigência de correspondência mínima entre a estrutura do save de origem e a referência de destino.
- Metadados JKSV continuam sendo obtidos exclusivamente do backup de referência do Switch 1.

### Limitações
- Os dados do save são copiados sem descriptografia ou conversão interna.
- A compatibilidade depende de a ferramenta de exportação do Switch 2 fornecer arquivos com estrutura compatível com o save do jogo no Switch 1.
- A presença de um jogo no Ounce2NX não garante, por si só, exportação ou migração de saves compatível.

## [1.0.0] - 2026-12-09

### Adicionado
- Interface gráfica em português para Windows e Linux.
- Leitura de save de Pokopia exportado pelo Fritchii em ZIP ou pasta.
- Validação dos sete arquivos B00/G00/S00 esperados.
- Leitura de metadados JKSV de um backup de referência.
- Geração de backup JKSV em pasta e ZIP.
- Relatório de integridade SHA-256.
- Testes automatizados e CI para GitHub Actions.

### Segurança
- Validação de integridade de ZIP e limites de tamanho/entradas.
- Leitura restrita aos caminhos esperados.
- Proteção contra sobrescrita de resultados existentes.
