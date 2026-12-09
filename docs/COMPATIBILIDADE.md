# Compatibilidade

## Modelo de compatibilidade

A versão 1.1.0 não exige seleção de jogo nem usa Title IDs fixos. Ela recebe:

1. Um save exportado do Switch 2, em ZIP ou pasta.
2. Um backup de referência do mesmo jogo, feito no Switch 1 pelo JKSV.

O app localiza os metadados JKSV do backup e compara os caminhos relativos dos arquivos com a origem. Quando encontra correspondência suficiente, copia a árvore de arquivos do Switch 2 sem alterar seu conteúdo e usa os metadados JKSV do Switch 1 para montar o backup.

Isso remove dependências específicas de Pokopia do programa. Não torna, porém, todos os formatos de save automaticamente compatíveis: os caminhos e arquivos precisam corresponder entre a origem exportada e o destino preparado.

## Jogos listados pelo Ounce2NX

A lista do projeto Ounce2NX consultada para esta versão informa:

| Jogo | Estado informado pelo Ounce2NX |
|---|---|
| Pokopia | Perfil disponível |
| Mario Tennis Fever | Perfil disponível |
| Fast Fusion | Em desenvolvimento |

Consulte a [lista oficial e o estado atualizado dos perfis](https://github.com/traumzip/Ounce2NX). Outros jogos aparecem como não testados pelo projeto.

A listagem do Ounce2NX descreve compatibilidade de execução no Switch 1, não uma garantia de exportação ou migração de saves. O Lonely Switch Save Bridge só consegue preparar a transferência quando você dispõe do save exportado do Switch 2 e a estrutura interna dele corresponde ao backup de referência do JKSV no Switch 1.

## Requisitos para transferir um jogo

- O jogo precisa estar instalado e ter criado um save inicial no Switch 1.
- É necessário fazer um backup JKSV desse save no Switch 1.
- É necessário exportar o save do Switch 2 por uma ferramenta compatível com o jogo.
- O backup JKSV de referência precisa conter metadados válidos e arquivos de save.
- A estrutura relativa dos arquivos precisa ter correspondência suficiente para identificar a origem correta.

## Limitações

- O programa não descriptografa, decodifica ou converte o conteúdo dos arquivos.
- O programa não fabrica metadados JKSV.
- A correspondência estrutural não comprova que o save é semanticamente válido para o jogo ou para uma versão específica.
- Sempre mantenha backups independentes dos saves dos dois consoles.
- Restaure primeiro em um ambiente de teste e confira o progresso antes de continuar jogando.
