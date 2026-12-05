# IDP — Transformação Digital no Governo (TDG)

Exercícios da matéria, um por pasta. Cada pasta é avaliada pelo [autograde-idp](https://github.com/alexlopespereira/autograde-idp).

| Exercício | Tema | Pasta |
|---|---|---|
| 1.2 | Primeiros passos com Git e GitHub | [exercicio-1.2](exercicio-1.2/) |
| 2.1 | Mapa de Atores da Jornada: Seguro-Desemprego pela URA da CAIXA | [exercicio-2.1](exercicio-2.1/) |
| 4.1 | API REST de TODO list (POST, GET e PUT) em FastAPI | repo próprio: [jcecilio/idp-4.1-api-tarefas](https://github.com/jcecilio/idp-4.1-api-tarefas) |
| 4.2 | MCP server que consome a API do 4.1 | repo próprio: [jcecilio/idp-4.2-mcp-tarefas](https://github.com/jcecilio/idp-4.2-mcp-tarefas) |

## Como validar um exercício

O autograde lê os arquivos da pasta em que é executado:

```bash
cd exercicio-2.1
autograde validar 2.1
```

> **Exercícios com execução real (4.x) ficam em repositório próprio.** Nesses exercícios o autograder confere a estrutura **no GitHub**, a partir da **raiz** do repositório (por exemplo, `app/main.py`), e não da subpasta. O 4.1 começou aqui em `exercicio-4.1/`, tirou 89/100 por causa disso e foi movido para um repo próprio com `git subtree split`, preservando o histórico (veja o PR #1 deste repo).

## Como adicionar um exercício novo

```bash
mkdir exercicio-X.Y && cd exercicio-X.Y
# criar os arquivos pedidos no enunciado
git add . && git commit -m "Exercício X.Y: ..." && git push
```

> O exercício 1.2 foi importado do repositório original `exercicio-12`, que continua existindo porque foi o repositório avaliado naquele exercício.
