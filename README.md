# Lonely Switch Save Bridge

Ferramenta para preparar a transferência de saves de jogos do **Nintendo Switch 2 para o Nintendo Switch 1**, organizando os arquivos exportados em um backup que possa ser restaurado pelo JKSV.

O objetivo do projeto é oferecer um fluxo reutilizável para **diferentes jogos**, sem limitar a proposta do programa a um título específico. A compatibilidade, porém, depende da estrutura do save, dos metadados exigidos pelo jogo e dos formatos aceitos pelas ferramentas de origem e destino.

> **Estado atual:** a versão publicada implementa somente o perfil de Pokopia (exportação pelo Fritchii e restauração pelo JKSV). O suporte a outros jogos ainda precisa ser implementado e validado individualmente. A proposta é ampliar o programa por perfis de compatibilidade, não afirmar que qualquer save já pode ser convertido.

## Visão geral

O Lonely Switch Save Bridge funciona como uma ponte entre um save exportado no Switch 2 e a estrutura de backup utilizada no Switch 1.

A ferramenta foi pensada para:

- receber arquivos exportados ou pastas de save extraídas;
- identificar e validar a estrutura esperada para o jogo selecionado;
- preparar os metadados necessários a partir de um backup de referência válido do console de destino;
- preservar os dados originais do save sempre que o formato permitir;
- gerar um backup organizado para restauração manual;
- produzir relatórios de integridade com hashes SHA-256;
- manter todo o processamento local, sem enviar saves para servidores.

## Compatibilidade

A compatibilidade não é automática nem universal. Cada jogo pode utilizar arquivos, diretórios, identificadores e metadados diferentes. Um perfil precisa conhecer essas particularidades antes de aceitar e preparar um save.

| Jogo / fluxo | Situação |
|---|---|
| Pokopia: Fritchii (Switch 2) → JKSV (Switch 1) | Implementado na versão 1.0.0 |
| Outros jogos de Switch 2 → Switch 1 | Ainda não implementados |

### Como o suporte a novos jogos será organizado

A expansão está planejada por **perfis de jogo**. Cada perfil deverá definir, conforme a necessidade:

- identificadores do jogo na origem e no destino;
- estrutura de pastas e arquivos obrigatórios;
- formato de exportação reconhecido;
- metadados necessários para o backup no Switch 1;
- verificações de integridade e regras específicas de compatibilidade;
- procedimento recomendado para restauração.

Um jogo só deverá ser marcado como compatível depois que seu perfil tiver sido implementado e testado com backups reais e cópias de segurança.

## O que a versão atual faz

No perfil de Pokopia, a versão 1.0.0:

- lê um ZIP exportado pelo Fritchii ou uma pasta extraída;
- localiza e valida os sete arquivos de Pokopia em `B00/`, `G00/` e `S00/`;
- reutiliza o arquivo `.nx_save_meta.bin` de um backup de referência criado pelo JKSV no Switch 1;
- copia os arquivos do save sem alterar seus bytes;
- gera um backup em formato de pasta e outro em ZIP;
- cria um relatório de integridade com hashes SHA-256.

## Limitações importantes

- A versão 1.0.0 **não converte saves de qualquer jogo**. Seu único perfil implementado é o de Pokopia.
- O programa não descriptografa, decodifica nem modifica o conteúdo dos arquivos BIN.
- Não cria metadados JKSV do zero: no perfil atual, é necessário fornecer um backup de referência válido.
- Não instala jogos, NSPs ou patches, nem acessa NAND ou emuMMC.
- Não restaura o backup no console. A restauração é feita manualmente pelo JKSV.
- A compatibilidade entre versões do jogo, ferramentas de exportação e homebrew precisa ser verificada antes de restaurar.

## Requisitos

- Windows 10/11 ou Linux com ambiente gráfico.
- Python 3.10 ou superior.
- Tkinter.
- Para o perfil atual de Pokopia: ZIP do Fritchii (ou pasta extraída) e backup de referência JKSV do jogo no Switch 1.

O programa usa apenas a biblioteca padrão do Python.

## Preparar os consoles

O procedimento exato poderá variar conforme o jogo e o perfil de compatibilidade. Para o perfil de Pokopia atualmente implementado:

1. Instale e abra Pokopia no Switch 1 de destino.
2. Inicie o jogo uma vez para criar o save inicial.
3. Feche o jogo completamente.
4. Abra o JKSV e crie um backup desse save inicial.
5. Copie o backup para o computador.
6. Exporte o save do Switch 2 usando o fluxo compatível com o perfil de Pokopia.

Use um backup de referência do mesmo jogo, usuário e console no qual o save será restaurado. Faça também uma cópia de segurança de qualquer progresso existente antes de restaurar.

## Instalação e execução

### Windows

1. Instale Python 3.10+ em https://www.python.org/downloads/.
2. Durante a instalação, habilite **Add Python to PATH**.
3. Extraia o repositório.
4. Execute `INICIAR-WINDOWS.bat`.

### Debian, Ubuntu e Linux Mint

```bash
sudo apt update
sudo apt install python3 python3-tk
```

Depois, na pasta do projeto:

```bash
chmod +x iniciar-linux.sh
./iniciar-linux.sh
```

Também é possível executar diretamente:

```bash
python3 lonely_switch_save_bridge.py
```

## Converter um save

Na versão atual, a interface oferece o fluxo de Pokopia:

1. Em **Save exportado pelo Fritchii**, selecione o ZIP de exportação ou a pasta extraída.
2. Em **Backup de referência do JKSV**, selecione o ZIP ou a pasta de backup criado no Switch 1.
3. Escolha uma pasta de saída.
4. Defina o nome do backup.
5. Clique em **Analisar e converter**.
6. Confira o log e o relatório SHA-256.

A conversão é interrompida se os arquivos obrigatórios estiverem ausentes, se o metadado JKSV não for válido ou se forem encontrados múltiplos saves candidatos com dados diferentes.

## Restaurar pelo JKSV

No perfil atual de Pokopia, o resultado contém uma pasta de backup e um ZIP equivalente. Copie **somente uma das alternativas** para `/JKSV/Pokopia/` no microSD, conforme o formato de backup utilizado pela sua instalação do JKSV.

No console:

1. Inicie o Switch 1 e abra o JKSV.
2. Selecione o mesmo usuário usado no backup de referência.
3. Entre em Pokopia e selecione o backup gerado.
4. Confirme que existe um backup independente do save atual.
5. Restaure e aguarde a conclusão.
6. Abra o jogo e confira o progresso.

Se o jogo iniciar uma partida nova, não avance nem salve por cima do progresso que deseja recuperar. Feche o jogo e preserve os arquivos originais para análise.

## Detalhes do perfil Pokopia (versão 1.0.0)

Arquivos reconhecidos:

```text
B00/CMNDAT.BIN
B00/SCSHDAT.BIN
B00/STGDAT01.BIN
G00/CMNDAT.BIN
G00/SCSHDAT.BIN
G00/STGDAT01.BIN
S00/SYDAT.BIN
```

Identificadores configurados:

| Etapa | Title ID |
|---|---|
| Origem Fritchii / Switch 2 | `0400A3A01EE4C000` |
| Perfil de destino Ounce2NX / Switch 1 | `0100289584648000` |

Esses identificadores e arquivos são específicos do perfil de Pokopia. Não devem ser reutilizados como padrão para outros jogos.

## Segurança e privacidade

- O processamento é local e offline.
- O programa não extrai caminhos arbitrários do ZIP de origem.
- Há limites de entradas e de tamanho descompactado.
- Resultados existentes não são sobrescritos.
- Não publique saves pessoais, `.nx_save_meta.bin`, chaves do console ou dumps de jogos em issues ou pull requests.

## Testes

```bash
python -m unittest discover -s tests -v
python -m compileall -q lonely_switch_save_bridge.py tests
```

O GitHub Actions executa os testes em Windows e Linux com Python 3.10, 3.12 e 3.13.

## Estrutura do projeto

```text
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
```

## Como contribuir com novos jogos

Contribuições para novos perfis de compatibilidade são bem-vindas. Antes de implementar um jogo, documente a ferramenta de exportação, a estrutura do save, os metadados exigidos no destino e o procedimento de restauração. Testes devem verificar arquivos ausentes, saves ambíguos, integridade dos dados e preservação de backups existentes.

Não envie saves pessoais, chaves ou dumps de jogos. Consulte [CONTRIBUTING.md](CONTRIBUTING.md) e [SECURITY.md](SECURITY.md) antes de abrir uma contribuição.

## Licença

Distribuído sob a licença [MIT](LICENSE).
