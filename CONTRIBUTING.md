# Contribuindo

Obrigado pelo interesse em contribuir com o Lonely Switch Save Bridge.

## Antes de abrir uma issue

- Pesquise se o problema já foi relatado.
- Informe sistema operacional e versão do Python.
- Informe versões do jogo, JKSV e Ounce2NX quando relevantes.
- Descreva passos para reproduzir e inclua a mensagem de erro.

## Privacidade

**Nunca publique** saves pessoais, `.nx_save_meta.bin`, chaves do console, dumps ou dados privados. Use arquivos sintéticos para demonstrar problemas.

## Alterações

1. Crie uma branch a partir de `main`.
2. Faça uma alteração pequena e focada.
3. Adicione ou atualize testes.
4. Execute `python -m unittest discover -s tests -v`.
5. Execute `python -m compileall -q lonely_switch_save_bridge.py tests`.
6. Abra um pull request explicando a mudança e os testes.

## Novos jogos

Não reutilize o perfil de Pokopia para outro título. Cada jogo precisa de identificação, arquivos obrigatórios, metadados esperados e testes próprios. Não declare compatibilidade antes de validá-la.
