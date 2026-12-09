# Lonely Switch Save Bridge

Utilitário gráfico para Windows e Linux que organiza um save de **Pokopia exportado pelo Fritchii** no formato de backup utilizado pelo **JKSV** no Nintendo Switch 1.

> **Escopo da versão 1.0.0:** suporte específico ao fluxo de Pokopia descrito aqui. Este projeto não é um conversor universal de saves.

## O que faz

- Lê um ZIP exportado pelo Fritchii ou uma pasta de save extraída.
- Localiza e valida os sete arquivos de Pokopia em `B00/`, `G00/` e `S00/`.
- Reutiliza o arquivo `.nx_save_meta.bin` de um backup de referência criado pelo JKSV no Switch 1.
- Copia os arquivos do save sem alterar seus bytes.
- Gera um backup em formato de pasta e outro em ZIP.
- Cria relatório de integridade com hashes SHA-256.

Todo o processamento ocorre localmente. Nenhum save é enviado para servidores.

## O que não faz

- Não descriptografa, decodifica ou modifica o conteúdo dos arquivos BIN.
- Não cria metadados JKSV do zero.
- Não instala jogos, NSPs, patches, nem acessa NAND ou emuMMC.
- Não restaura o backup no console. A restauração é feita manualmente pelo JKSV.
- Não oferece suporte a outros jogos nesta versão.

## Requisitos

- Windows 10/11 ou Linux com ambiente gráfico.
- Python 3.10 ou superior.
- Tkinter.
- ZIP do Fritchii (ou pasta extraída) e backup de referência JKSV do Pokopia.

O programa usa apenas a biblioteca padrão do Python.

## Preparar o Switch 1

1. Instale e abra Pokopia no console de destino.
2. Inicie o jogo uma vez para criar o save inicial.
3. Feche o jogo completamente.
4. Abra o JKSV e crie um backup desse save inicial.
5. Copie o backup para o computador.

Use o backup de referência do mesmo jogo, console e usuário no qual o save será restaurado. Faça também uma cópia de segurança de qualquer progresso existente antes de restaurar.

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

## Converter

1. Em **Save exportado pelo Fritchii**, selecione o ZIP de exportação ou a pasta extraída.
2. Em **Backup de referência do JKSV**, selecione o ZIP ou pasta de backup criado no Switch 1.
3. Escolha uma pasta de saída.
4. Defina o nome do backup.
5. Clique em **Analisar e converter**.
6. Confira o log e o relatório SHA-256.

O programa interrompe a conversão se não encontrar todos os arquivos obrigatórios, se o metadado JKSV não for válido ou se houver múltiplos saves candidatos com dados diferentes.

## Restaurar pelo JKSV

O resultado contém uma pasta de backup e um ZIP equivalente. Copie **somente uma das alternativas** para `/JKSV/Pokopia/` no microSD, conforme o formato de backup utilizado pela sua instalação do JKSV.

No console:

1. Inicie o Switch e abra o JKSV.
2. Selecione o mesmo usuário usado no backup de referência.
3. Entre em Pokopia e selecione o backup gerado.
4. Confirme que existe um backup independente do save atual.
5. Restaure e aguarde a conclusão.
6. Abra o jogo e confira o progresso.

Se Pokopia iniciar um jogo novo, não avance nem salve por cima do progresso que deseja recuperar. Feche o jogo e preserve os arquivos originais para análise.

## Arquivos do save reconhecidos

```text
B00/CMNDAT.BIN
B00/SCSHDAT.BIN
B00/STGDAT01.BIN
G00/CMNDAT.BIN
G00/SCSHDAT.BIN
G00/STGDAT01.BIN
S00/SYDAT.BIN
```

Identificadores configurados no perfil da versão 1.0.0:

| Etapa | Title ID |
|---|---|
| Origem Fritchii / Switch 2 | `0400A3A01EE4C000` |
| Perfil de destino Ounce2NX / Switch 1 | `0100289584648000` |

## Segurança e privacidade

- O processamento é local e offline.
- O programa não extrai caminhos arbitrários do ZIP de origem.
- Há limites de entradas e tamanho descompactado.
- Resultados existentes não são sobrescritos.
- Não publique saves pessoais, `.nx_save_meta.bin`, chaves do console ou dumps de jogos em issues ou pull requests.

## Testes

```bash
python -m unittest discover -s tests -v
python -m compileall -q lonely_switch_save_bridge.py tests
```

O GitHub Actions executa os testes em Windows e Linux com Python 3.10, 3.12 e 3.13.

## Estrutura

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

## Limitações conhecidas

- A versão 1.0.0 é específica para Pokopia.
- O conteúdo binário do save não é convertido nem modificado.
- É obrigatório fornecer metadados JKSV de referência do console e usuário de destino.
- Atualizações de Pokopia, JKSV ou Ounce2NX podem alterar a compatibilidade. Faça backup antes de restaurar.

## Contribuição e licença

Consulte [CONTRIBUTING.md](CONTRIBUTING.md) antes de abrir uma contribuição. O projeto é distribuído sob a licença [MIT](LICENSE).
