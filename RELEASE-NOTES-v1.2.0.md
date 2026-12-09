# 🚀 Lonely Switch Save Bridge v1.2.0

**Data:** 09/12/2026  
**Plataforma:** Windows 10/11 (x64) e Linux (x86_64)

Uma atualização focada em simplificar a seleção dos saves e deixar o arquivo final pronto para ser organizado no cartão SD e restaurado pelo JKSV.

## ✨ Novidades

- 📂 **Downloads como destino padrão:** os arquivos gerados agora são salvos inicialmente na pasta `Downloads` do usuário.
- 🧭 **Seleção guiada do formato:** ao clicar em **Selecionar** para qualquer um dos dois saves, o aplicativo pergunta qual é a estrutura do arquivo.
- 🗂️ **Opções de seleção:** a janela oferece os botões **.zip**, **Pasta** e **Cancelar**.
- 📦 **Um único arquivo de saída:** o aplicativo agora gera somente um ZIP, sem criar uma pasta extraída ou um relatório separado.
- 🎮 **Estrutura JKSV direta:** o ZIP contém `.nx_save_meta.bin` e as pastas/arquivos do save diretamente na raiz, sem adicionar uma camada `JKSV/<jogo>/<backup>` dentro do arquivo.

## 🎨 Melhorias na interface

- 🪟 Janela de escolha do formato centralizada em relação à janela principal do aplicativo.
- ✍️ Texto da pergunta exibido sem negrito.
- ✅ A opção **Cancelar** fecha a seleção sem alterar o caminho já escolhido.

## 🧰 Como funciona a saída

1. Selecione o save de origem do Nintendo Switch 2.
2. Escolha se ele está em um arquivo `.zip` ou em uma pasta.
3. Selecione o backup de referência do Nintendo Switch 1 criado pelo JKSV.
4. Informe o nome do arquivo e, quando necessário, escolha outra pasta de saída.
5. Clique em **Analisar e preparar backup**.

O resultado será um único arquivo `.zip` na pasta de saída. Ao extrair no cartão SD, coloque o conteúdo dentro de uma nova pasta de backup do jogo em `/JKSV/<jogo>/<nome-do-backup>/`, mantendo `.nx_save_meta.bin` junto às pastas e arquivos do save.

## 💻 Downloads portáteis

Não é necessário instalar Python para executar os aplicativos.

| Sistema | Pacote | Download |
|---|---|---|
| 🪟 Windows | `LonelySwitchSaveBridge.exe` | [Baixar pacote Windows](https://github.com/L0nker/Lonely-Switch-Save-Bridge/actions/runs/48344599271) |
| 🐧 Linux | AppImage e alternativa `.tar.gz` | [Baixar pacote Linux](https://github.com/L0nker/Lonely-Switch-Save-Bridge/actions/runs/48344599271) |

Abra a execução do GitHub Actions e baixe o pacote correspondente na seção **Artifacts**. Os artifacts desta execução são temporários e estão programados para expirar em **08/01/2027**.

## 🧪 Validação

- ✅ Testes automatizados aprovados em Windows e Ubuntu.
- ✅ Matriz aprovada com Python 3.10, 3.12 e 3.13.
- ✅ Aplicativo portátil Windows (.exe) compilado com sucesso.
- ✅ Aplicativo portátil Linux (AppImage e .tar.gz) compilado com sucesso.

## ⚠️ Observações importantes

- É necessário fornecer um backup de referência JKSV válido do mesmo jogo no Switch 1.
- O aplicativo compara a estrutura dos arquivos e reutiliza os metadados JKSV da referência.
- O conteúdo dos arquivos de save é copiado sem descriptografia ou conversão de formatos proprietários.
- A presença de um jogo no Ounce2NX não garante, por si só, que o save possa ser exportado ou transferido.

## 🔖 Build

- **Versão:** `1.2.0`
- **Commit:** [`1ace65c`](https://github.com/L0nker/Lonely-Switch-Save-Bridge/commit/1ace65ca9e2fa28a5af0ad524fcb908f8cfdda1d)
- **Testes:** [Execução aprovada](https://github.com/L0nker/Lonely-Switch-Save-Bridge/actions/runs/48344599183)
- **Builds:** [Execução aprovada](https://github.com/L0nker/Lonely-Switch-Save-Bridge/actions/runs/48344599271)
