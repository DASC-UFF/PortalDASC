# Repo Security

O time compartilha as regras pelo Git. Cada pessoa ativa os hooks no próprio clone. As políticas de merge e de segurança do GitHub ficam a cargo de quem administra o repositório.

## Qual script enviar

| Destinatário | Guia para enviar junto | O que executar |
| --- | --- | --- |
| Desenvolvedor | [Ativar os hooks](setup_local_security.md) | [setup_local_security.py](setup_local_security.py) uma vez por clone |
| DevOps | [Preparar o projeto](setup_repo_files.md) | [setup_repo_files.py](setup_repo_files.py) ao criar o projeto ou atualizar as regras |
| Administrador | [Configurar o GitHub](setup_github_security.md) | [setup_github_security.py](setup_github_security.py) após validar o CI ou ao mudar as políticas |

**Envie um arquivo Python e o guia de mesmo nome para cada pessoa.** Os três scripts da tabela funcionam isoladamente com Python 3.10 ou superior. Apenas o comando combinado precisa dos quatro arquivos Python juntos.

## Primeira configuração de uma equipe

1. DevOps gera os arquivos com `--profile team`, revisa as diferenças e integra o PR na branch padrão.
2. Cada desenvolvedor atualiza ou clona o projeto, revisa as configurações e ativa os hooks. A partir daí, as mudanças nas regras chegam pelo Git.
3. A equipe valida os workflows em um novo PR. O administrador aplica as políticas com `--profile team` e confere os avisos. Se algum check ou o CodeQL estiver pendente, valida a execução e reaplica.

A visibilidade é detectada automaticamente nos comandos de DevOps e administração. Ela independe do perfil. O perfil padrão é `personal`. No instalador local, as regras vêm dos arquivos do projeto.

## Comando combinado

O [setup_repo_security.py](setup_repo_security.py) continua disponível para quem executa várias etapas. Mantenha todos os arquivos Python desta pasta juntos. Execute a partir da pasta dos scripts e substitua o caminho pelo diretório raiz do projeto.

~~~bash
python3 setup_repo_security.py /caminho/do/projeto --dry-run
python3 setup_repo_security.py /caminho/do/projeto
python3 setup_repo_security.py /caminho/do/projeto --profile team --apply-github
~~~

Por padrão, o comando gera arquivos e instala o hook em um clone Git. Use `--no-pre-commit-install` para dispensar a instalação. Com `--apply-github`, uma falha na instalação local ainda permite executar a etapa remota e produz código de saída diferente de zero. Os arquivos gerados precisam ser publicados para que o GitHub execute os workflows.

Sem `--apply-github`, o comando mantém o atalho legado `--repo /caminho/absoluto` quando o caminho posicional está ausente ou é `.`. Com `--apply-github`, use `--repo org/projeto` para indicar o destino remoto.

O comando aceita as opções dos guias de DevOps e administração. A simulação `--dry-run` é offline. Use `--public` ou `--private` para simular uma visibilidade específica. Na execução real, uma falha na detecção automática interrompe o processo antes de gravar arquivos.

## Testes

Na raiz deste repositório de utilitários, execute as duas suítes com a API simulada.

~~~bash
python3 -m unittest discover -v -s tests -p "test_*security*.py"
~~~
