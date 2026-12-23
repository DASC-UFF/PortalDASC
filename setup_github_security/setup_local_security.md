# Ativar a segurança no seu clone

Execute `setup_local_security.py` uma vez por clone, depois que o DevOps publicar as configurações do projeto. Este guia e o instalador são suficientes. Você não precisa de token, GitHub CLI, perfil ou acesso administrativo ao GitHub.

## Antes de instalar

- Tenha Python 3.10 ou superior, Git e pre-commit disponíveis no terminal. Se já usa uv, instale o pre-commit com `uv tool install pre-commit`.
- Guarde o instalador fora do projeto. Abra o terminal na raiz do clone, onde fica `.git`.
- Confira se `.pre-commit-config.yaml` está versionado e revise as regras em uma branch confiável. Os hooks executam código. A instalação recusa alterações locais nessa configuração e em `.gitleaks.toml`.

## Instalar

Ajuste o caminho do instalador. O ponto final representa a pasta atual.

~~~bash
python3 ~/ferramentas/setup_local_security.py . --dry-run
python3 ~/ferramentas/setup_local_security.py .
~~~

No PowerShell do Windows, com o inicializador Python instalado, use por exemplo

~~~powershell
py -3 "$HOME\ferramentas\setup_local_security.py" .
~~~

A simulação verifica o clone e localiza o pre-commit. A execução real valida a configuração, prepara os ambientes dos hooks e confirma que o Git tem um hook executável. Procure a mensagem `[ok] Hook instalado`. Os arquivos versionados permanecem intactos.

A primeira instalação pode baixar dependências. Para adiar essa preparação até o primeiro commit, acrescente `--skip-install-hooks`. Para consultar a ajuda, use `-h`.

## Se algo falhar

| Sintoma | O que conferir |
| --- | --- |
| Configuração ausente ou fora do Git | Confirme a pasta e a branch. Se o arquivo ainda não foi publicado, procure o DevOps. |
| Alterações locais | Confira `git status --short -- .pre-commit-config.yaml .gitleaks.toml` e revise as mudanças antes de repetir. |
| pre-commit ausente | Confira `pre-commit --version` e o PATH do terminal. |
| Falha ao preparar ambientes | Verifique a rede e o proxy. Após corrigir o acesso, repita o comando. |

No próximo commit, as verificações seguem a configuração versionada. O modelo padrão verifica segredos, chaves privadas, arquivos grandes, conflitos, YAML, TOML e JSON. Ele também pode bloquear commits diretos na branch padrão. Nesse caso, trabalhe em uma branch de desenvolvimento.
