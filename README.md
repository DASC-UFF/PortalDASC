# Portal do DASC

Portal do Diretório Acadêmico de Tecnologia de Computação da UFF: comunicados, vagas, eventos, provas e mini sistemas da comunidade.

## Pré-requisitos

- Git
- Node.js 26
- pnpm (`npm install -g pnpm`)
- Docker Desktop, aberto e rodando

## Primeira vez

No cmd do Windows:

```bat
git clone https://github.com/DASC-UFF/PortalDASC.git
cd PortalDASC
copy .env.example .env
pnpm install
pnpm db:up
```

No Mac ou Linux, troque `copy` por `cp`.

## Comandos

| Comando | O que faz |
|---|---|
| `pnpm db:up` | Liga o banco e espera ficar pronto |
| `pnpm db:down` | Desliga o banco, sem apagar os dados |
| `pnpm db:logs` | Mostra os logs do banco |

## Como contribuir

1. Atualize a `main`: `git switch main` e `git pull`
2. Crie uma branch: `git switch -c feat/nome-da-tarefa`
3. Faça o commit: `git commit -m "feat: descrição curta"`
4. Envie: `git push -u origin feat/nome-da-tarefa`
5. Abra o Pull Request e peça a revisão de um colega

Nunca envie o arquivo `.env` nem senhas para o repositório.

## Problemas comuns

- **`Unsupported engine`:** seu Node não é o 26. Confira com `node -v`.
- **`copie o .env.example para .env`:** falta criar o arquivo `.env`.
- **Porta 5432 em uso:** há outro PostgreSQL ligado na sua máquina. Pare esse serviço e tente de novo.

## Integrantes:

- Wenesley Azevedo **(`QA`)**
- Marcelo Almeida **(`DevOps`)**
