# Compatibilidade

## Perfil implementado na versão 1.0.0

| Item | Valor |
|---|---|
| Jogo | Pokopia |
| Origem | Save exportado pelo Fritchii |
| Title ID de origem | `0400A3A01EE4C000` |
| Destino | Backup JKSV do perfil Pokopia usado pelo Ounce2NX |
| Title ID de destino | `0100289584648000` |
| Metadados | `.nx_save_meta.bin` de backup JKSV criado no Switch 1 de destino |
| Arquivos | 7 arquivos em `B00`, `G00` e `S00` |

## Arquivos requeridos

```text
B00/CMNDAT.BIN
B00/SCSHDAT.BIN
B00/STGDAT01.BIN
G00/CMNDAT.BIN
G00/SCSHDAT.BIN
G00/STGDAT01.BIN
S00/SYDAT.BIN
```

A regressão do fluxo usado para desenvolver a versão 1.0.0 comparou o pacote gerado com o backup JKSV corrigido usado no procedimento de migração: os oito caminhos e seus conteúdos foram idênticos byte a byte. Isso não garante compatibilidade com futuras versões do jogo, JKSV, Ounce2NX ou outros títulos.
