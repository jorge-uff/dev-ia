# DevIA – IA no fluxo de trabalho do desenvolvedor

Aplicação Web em Flask (Trabalho 2 de Desenvolvimento Web) que transforma o site estático do Trabalho 1
em uma aplicação dinâmica com persistência de dados.

- **Aplicação em execução:** https://jorgecoutinho.pythonanywhere.com/

## Grupo

**Nome do grupo: Jorge Coutinho, Daniel Touchon, Theodoro Ribeiro, Luis Texeira e Murilo Cassuce

| Integrante | Responsabilidade |
|---|---|
| Jorge Coutinho | Base do projeto: estrutura, configuração (`.env`), banco, log, template base, página inicial, fix forms, deploy e README |
| Daniel Touchon | Comparativo de Modelos (`app/modelos`): model `ModeloIA`, form `ModeloForm`, CRUD |
| Theodoro Ribeiro| Engenharia de Prompt (`app/prompts`): models `Tecnica` e `Prompt`, form `PromptForm`, histórico |
| Luis Texeira | Boas Práticas (`app/praticas`): models `ItemChecklist` e `Avaliacao`, form `ChecklistForm`, histórico |
| Murilo Cassuce| Contato (`app/contato`): model `Mensagem`, form `ContatoForm`; páginas de erro (`app/erros`) |

## Tecnologias

Flask, Jinja2, Flask-WTF, Flask-SQLAlchemy (SQLite), python-dotenv, Bootstrap 5 e logging do Python.

## Organização da aplicação

```
devia/
├── app/
│   ├── __init__.py        # create_app(): configuração, banco, CSRF, log e registro dos blueprints
│   ├── config.py          # configurações lidas do arquivo .env
│   ├── extensions.py      # instâncias compartilhadas: db (SQLAlchemy) e csrf
│   ├── main/              # página inicial (/)
│   ├── modelos/           # comparativo de modelos de IA (/modelos)
│   ├── prompts/           # engenharia de prompt (/prompts)
│   ├── praticas/          # boas práticas e checklist (/boas-praticas)
│   ├── contato/           # contato e sugestões (/contato)
│   ├── erros/             # páginas de erro 404 e 500
│   ├── templates/         # base.html + uma pasta de templates por blueprint
│   └── static/            # css/ e js/
├── parte1/                # HTML original do Trabalho 1 (referência)
├── logs/app.log           # log da aplicação (gerado ao executar)
├── seed.py                # popula o banco com dados iniciais
├── run.py                 # ponto de entrada para desenvolvimento
├── requirements.txt
└── .env.example
```

Cada blueprint segue o mesmo padrão:

| Arquivo | Conteúdo |
|---|---|
| `__init__.py` | cria o `Blueprint` e importa rotas e models |
| `routes.py` | rotas (views) |
| `models.py` | models SQLAlchemy |
| `forms.py` | formulários Flask-WTF |
| `seed.py` | função `seed()` com dados iniciais |

### Log

O log é configurado em `app/__init__.py`: as mensagens vão para o console e para `logs/app.log`
(arquivo com rotação de 1 MB e 5 cópias). Toda requisição é registrada em nível DEBUG, e as ações de
criação, edição e exclusão são registradas em nível INFO. O nível pode ser alterado pela variável
`LOG_LEVEL` no `.env`.

## Como executar localmente

```bash
python -m venv venv
# Windows: venv\Scripts\activate    |    Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env               # e edite a SECRET_KEY
python seed.py
python run.py
```

Acesse http://127.0.0.1:5000.

## Guia do usuário

### Página inicial
A página inicial apresenta o site e tem atalhos para cada seção. O menu superior dá acesso a todas
as páginas; em telas pequenas ele fica recolhido no botão ☰.

### Comparativo de Modelos
<!-- modelos:inicio -->
- **Página:** o menu *Comparativo de Modelos* (`/modelos`) mostra uma tabela com os modelos de IA cadastrados, em ordem alfabética: nome, empresa, ponto forte, se é código aberto e um link para a documentação.
- **Filtrar:** digite no campo *Filtrar modelos...* para mostrar apenas as linhas que contêm o texto digitado.
- **Cadastrar:** clique em *+ Novo Modelo*, preencha nome (2 a 80 caracteres, sem repetir um nome existente), empresa (2 a 80), ponto forte (5 a 200), código aberto (*Sim*, *Não* ou *Parcialmente*) e, opcionalmente, a URL da documentação. Clique em *Salvar*. Campos inválidos são destacados com a mensagem de erro.
- **Código aberto:** aparece como etiqueta verde (*Sim*), vermelha (*Não*) ou amarela (*Parcialmente*).
- **Documentação:** o botão *Ir* abre a documentação do modelo em uma nova aba (aparece "-" quando não há URL).
- **Editar:** clique em *Editar* na linha do modelo, altere os campos e clique em *Salvar*.
- **Excluir:** clique em *Excluir* e confirme na janela que aparece.
<!-- modelos:fim -->

### Engenharia de Prompt
<!-- prompts:inicio -->
- **Página:** o menu *Engenharia de Prompt* (`/prompts`) apresenta as técnicas de prompt em um accordion: clique em cada técnica para ver a explicação e um exemplo.
- **Montar um prompt:** em *Monte seu prompt*, escolha a linguagem (Python, JavaScript, Java, C, C# ou *Outras*), descreva a tarefa (5 a 300 caracteres) e o nível de detalhe da resposta (*Só o código*, *Código comentado* ou *Passo a passo*). Clique em *Gerar prompt*.
- **Resultado:** o prompt gerado aparece em destaque logo abaixo do formulário e é salvo no histórico. Use o botão *Copiar* para levá-lo à área de transferência e colá-lo na ferramenta de IA. Com a opção *Outras*, o prompt pede que a IA escolha a linguagem mais adequada.
- **Histórico:** clique em *Ver histórico* (`/prompts/historico`) para ver os prompts gerados, do mais recente para o mais antigo, com linguagem, nível de detalhe e data (UTC). Cada prompt tem os botões *Copiar* e *Excluir* (com confirmação).
<!-- prompts:fim -->

### Boas Práticas e Ética
<!-- praticas:inicio -->
- **Página:** o menu *Boas Práticas* (`/boas-praticas`) mostra o ciclo de vida e a ética no uso de IA, seguidos do checklist.
- **Avaliar um projeto:** informe o nome do projeto, marque os itens do checklist (a barra de progresso atualiza na hora) e clique em *Salvar avaliação*. O percentual é calculado no servidor; a mensagem fica verde com 100% e amarela com menos.
- **Histórico:** `/boas-praticas/historico` lista as avaliações (projeto, data, percentual e itens marcados), da mais recente para a mais antiga.
- **Detalhe:** clique em *Detalhes* para ver quais itens foram marcados (verde) e quais não foram (vermelho).
<!-- praticas:fim -->

### Contato
<!-- contato:inicio -->
No menu superior, clique em **Contato**. Preencha nome, e-mail, assunto e mensagem
(10 a 2000 caracteres) e clique em **Enviar mensagem**. O sistema valida os campos,
salva a mensagem no banco SQLite e exibe uma confirmação.

Clique em **Mensagens recebidas** para consultar as sugestões, da mais recente para
a mais antiga. O e-mail é armazenado, mas não exibido na listagem pública.
Não envie informações sensíveis: a listagem não exige autenticação nesta versão acadêmica.

### Páginas de erro
Um endereço inexistente exibe a página 404; uma falha interna exibe a página 500
(com o modo debug desativado). Ambas oferecem um botão para voltar ao início e
registram a ocorrência no log da aplicação.
<!-- contato:fim -->
