# Lonely Switch Save Bridge

Ferramenta gráfica para preparar a transferência de saves de jogos do **Nintendo Switch 2 para o Nintendo Switch 1**, gerando um backup que pode ser restaurado pelo **JKSV**.

O app não pede que você escolha o jogo. Basta informar os dois arquivos ou pastas:

1. **Save de origem:** save exportado do Switch 2.
2. **Save de referência:** backup JKSV do mesmo jogo, criado no Switch 1 com Ounce2NX.

O programa identifica automaticamente a estrutura de arquivos em comum, utiliza o metadado JKSV do Switch 1 e prepara o backup com os dados do Switch 2.

> **Importante:** a transferência genérica depende de os arquivos internos do save terem caminhos compatíveis entre a origem e o destino. O app não descriptografa nem converte formatos proprietários. A presença de um jogo no Ounce2NX não garante, por si só, que exista uma ferramenta de exportação do save do Switch 2 ou que a migração tenha sido validada para aquele jogo.

## O que faz

- Lê um ZIP ou uma pasta extraída do save do Switch 2.
- Lê um ZIP ou uma pasta de backup do JKSV feito no Switch 1.
- Localiza automaticamente o arquivo de metadados JKSV do backup de referência.
- Detecta automaticamente a raiz do save do Switch 2 comparando os caminhos dos arquivos com os do backup de referência.
- Copia os arquivos da origem sem alterar seus bytes.
- Reutiliza os metadados JKSV do Switch 1.
- Gera um backup em formato de pasta e outro em ZIP.
- Cria um relatório de integridade com hashes SHA-256.
- Identifica a pasta de destino do jogo pelo caminho do backup JKSV, quando disponível.

Todo o processamento ocorre localmente. Nenhum save é enviado para servidores.

## Jogos no Ounce2NX

O Ounce2NX mantém perfis de jogos que podem ser executados no Switch 1. Na lista publicada pelo projeto consultado:

| Jogo | Situação informada pelo Ounce2NX |
|---|---|
| Pokopia | Perfil disponível |
| Mario Tennis Fever | Perfil disponível |
| Fast Fusion | Em desenvolvimento |

A lista pode mudar. Consulte a [página oficial do Ounce2NX](https://github.com/traumzip/Ounce2NX) para verificar os perfis atuais.

O Lonely Switch Save Bridge não mantém uma lista fixa de jogos nem exige seleção manual. Ele trabalha com a estrutura real dos dois saves. Para uma transferência funcionar, é necessário que:

- o jogo esteja instalado e tenha criado um save inicial no Switch 1 por meio do Ounce2NX;
- exista um backup JKSV desse save no Switch 1;
- o save do Switch 2 tenha sido exportado por uma ferramenta que disponibilize seus arquivos;
- a estrutura de arquivos da origem seja compatível com a estrutura do backup de referência.

No Pokopia, o fluxo de origem pode usar um ZIP ou pasta exportada pelo Fritchii. Para outros jogos, use uma ferramenta de exportação compatível com o respectivo jogo. O Fritchii não deve ser presumido como exportador universal.

## Requisitos para quem vai usar

- Windows 10/11 ou Linux x86_64 com ambiente gráfico.
- Save exportado do Switch 2 em ZIP ou pasta.
- Backup de referência do mesmo jogo, criado pelo JKSV no Switch 1.

**Não é necessário instalar Python ou Tkinter.** Baixe o pacote pronto na página de [Aplicativo portátil](https://github.com/L0nker/Lonely-Switch-Save-Bridge/actions/workflows/build-app.yml), abra a execução mais recente concluída com sucesso e escolha o artefato do seu sistema na seção **Artifacts**. Os pacotes incluem o runtime e os componentes necessários do aplicativo.

O pacote Linux é produzido como AppImage para x86_64. Como qualquer aplicativo gráfico Linux, ele ainda depende das bibliotecas gráficas básicas disponibilizadas pelo sistema.

## Preparar o Switch 1

Faça este procedimento para cada jogo que deseja receber:

1. Instale e configure o jogo no Switch 1 conforme as instruções do Ounce2NX.
2. Inicie o jogo uma vez para criar o save inicial.
3. Feche o jogo completamente.
4. Abra o JKSV e crie um backup do save desse jogo.
5. Copie o backup para o computador.

Use o backup de referência do mesmo jogo e usuário no qual o save será restaurado. Não use o backup de referência de outro jogo. Faça também uma cópia de segurança de qualquer progresso existente antes de restaurar.

## Instalação e execução

### Windows

1. Instale Python 3.10+ em https://www.python.org/downloads/.
2. Durante a instalação, habilite **Add Python to PATH**.
3. Extraia o repositório.
4. Execute o arquivo INICIAR-WINDOWS.bat.

### Debian, Ubuntu e Linux Mint

\`\`\`bash
sudo apt update
sudo apt install python3 python3-tk
\`\`\`

Depois, na pasta do projeto:

\`\`\`bash
chmod +x iniciar-linux.sh
./iniciar-linux.sh
\`\`\`

Também é possível executar diretamente:

\`\`\`bash
python3 lonely_switch_save_bridge.py
\`\`\`

## Preparar a transferência

1. Em **Save de origem • Switch 2**, selecione o ZIP ou a pasta exportada do Switch 2.
2. Em **Save de referência • Switch 1 / JKSV**, selecione o ZIP ou a pasta do backup criado no Switch 1 para o mesmo jogo.
3. Escolha a pasta de saída.
4. Defina o nome do backup.
5. Clique em **Analisar e preparar backup**.
6. Confira o log e o relatório SHA-256.

Não é necessário selecionar o jogo. O programa procura automaticamente o arquivo de metadados JKSV no backup do Switch 1 e compara os caminhos dos arquivos para localizar a raiz do save do Switch 2.

A operação é interrompida quando os metadados JKSV não são válidos, quando o backup de referência não contém arquivos de save ou quando as duas estruturas não têm correspondência suficiente. Se houver mais de um save de origem com a mesma estrutura, mas com dados diferentes, a operação também é interrompida para evitar escolher o perfil errado.

## Resultado e restauração

O resultado contém uma pasta de backup e um ZIP equivalente. A pasta do jogo é inferida a partir do local do backup JKSV selecionado. Quando essa informação não está disponível, o resultado usa a pasta Importado.

Copie **somente uma das alternativas** para a pasta /JKSV/<jogo>/ no microSD, conforme o formato de backup utilizado pela sua instalação do JKSV.

No console:

1. Abra o JKSV no Switch 1.
2. Selecione o mesmo usuário do backup de referência.
3. Entre no jogo correspondente e selecione o backup gerado.
4. Confirme que existe um backup independente do save atual.
5. Restaure e aguarde a conclusão.
6. Abra o jogo e confira o progresso.

Se o jogo iniciar uma partida nova, não avance nem salve por cima do progresso que deseja recuperar. Feche o jogo e preserve os arquivos originais para análise.

## O que o programa não faz

- Não descriptografa, decodifica nem modifica o conteúdo dos arquivos de save.
- Não transforma um formato de save incompatível em outro formato.
- Não cria metadados JKSV do zero. É necessário fornecer um backup de referência válido do Switch 1.
- Não instala jogos, NSPs ou patches, nem acessa NAND ou emuMMC.
- Não restaura o backup no console. A restauração é feita manualmente pelo JKSV.
- Não garante compatibilidade apenas porque um jogo aparece na lista do Ounce2NX.

## Segurança e privacidade

- O processamento é local e offline.
- O programa valida os caminhos encontrados dentro de ZIPs e rejeita caminhos de saída inseguros.
- Links simbólicos em ZIPs não são aceitos.
- Há limites de entradas e de tamanho descompactado.
- Resultados existentes não são sobrescritos.
- Não publique saves pessoais, metadados JKSV, chaves do console ou dumps de jogos em issues ou pull requests.

## Testes

\`\`\`bash
python -m unittest discover -s tests -v
python -m compileall -q lonely_switch_save_bridge.py tests
\`\`\`

O GitHub Actions executa os testes em Windows e Linux com Python 3.10, 3.12 e 3.13.

## Estrutura

\`\`\`text
.github/workflows/   CI do GitHub Actions
docs/                Guias de compatibilidade, desenvolvimento e publicação
tests/               Testes automatizados
CHANGELOG.md         Histórico de versões
CONTRIBUTING.md      Guia de contribuição
SECURITY.md          Política de segurança
LICENSE              Licença MIT
lonely_switch_save_bridge.py
INICIAR-WINDOWS.bat
iniciar-linux.sh
pyproject.toml
requirements.txt
\`\`\`

## Contribuição e licença

Consulte CONTRIBUTING.md antes de abrir uma contribuição. O projeto é distribuído sob a licença MIT.
