# DevIA – Parte 2 (Flask): plano e divisão de tarefas

## Ideia geral
Transformar as 4 páginas estáticas (Início, Modelos, Prompts, Boas Práticas) em uma aplicação Flask com
banco de dados (SQLite + SQLAlchemy), formulários Flask-WTF, templates Jinja2, `.env` (python-dotenv) e log.

Para evitar conflito de merge, **cada membro trabalha em um Blueprint próprio** (pasta, rotas, model, form e
templates separados). Só o Jorge mexe nos arquivos centrais; os demais só "registram" seu blueprint em uma linha.

## Estrutura alvo
```
devia/
├── app/
│   ├── __init__.py          # create_app(), registra blueprints, logging  (Jorge)
│   ├── config.py            # lê .env                                      (Jorge)
│   ├── extensions.py        # db = SQLAlchemy(), csrf                      (Jorge)
│   ├── main/                # rota "/" (início) + páginas de erro          (Jorge / Murilo)
│   ├── modelos/             # routes.py, models.py, forms.py              (Touchon)
│   ├── prompts/             # routes.py, models.py, forms.py              (Theodoro)
│   ├── praticas/            # routes.py, models.py, forms.py              (Luis)
│   ├── contato/             # routes.py, models.py, forms.py              (Murilo)
│   ├── templates/
│   │   ├── base.html        # navbar/footer comuns (Jorge)
│   │   └── <blueprint>/...  # cada um cria os seus
│   └── static/  css/ js/    # vindos da parte 1
├── logs/app.log             # gerado em execução (no .gitignore)
├── seed.py                  # popula o banco com dados iniciais
├── run.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Divisão

### Jorge – base do projeto (vai primeiro)
- Criar repo no GitHub, `.gitignore` (venv, `.env`, `*.db`, `logs/`), `requirements.txt`
  (Flask, Flask-SQLAlchemy, Flask-WTF, python-dotenv, email-validator).
- `create_app()`, `config.py` com `SECRET_KEY` e `DATABASE_URL` do `.env`, `.env.example`.
- **Log**: `RotatingFileHandler` em `logs/app.log` + console, nível DEBUG; logar cada requisição
  (`@app.before_request`) – os outros só usam `current_app.logger.info(...)`.
- Converter o layout comum em `templates/base.html` (navbar com `url_for`, footer, blocos
  `title`/`content`/`scripts`), mover `css/` e `js/` para `static/`.
- Blueprint `main`: rota `/` (index.html → Jinja).
- Esqueleto dos 4 blueprints vazios já registrados, para cada um só preencher.
- Ao final: deploy no PythonAnywhere e montagem do README (preâmbulo + estrutura).

### Touchon – Comparativo de Modelos (`/modelos`)
- Model `ModeloIA` (nome, empresa, ponto_forte, codigo_aberto, url_doc).
- Form `ModeloForm` (StringField, SelectField, validators).
- Rotas: `GET /modelos` (lista do banco, mantém filtro JS), `GET/POST /modelos/novo`,
  `GET/POST /modelos/<id>/editar`, `POST /modelos/<id>/excluir`.
- Dados atuais da tabela (GPT, Claude, Gemini, Llama, Mistral) no `seed.py`.

### Theodoro – Engenharia de Prompt (`/prompts`)
- Model `Prompt` (linguagem, tarefa, texto_gerado, criado_em).
- Form `PromptForm` substituindo o gerador em JS: o servidor monta o texto e salva.
- Rotas: `GET/POST /prompts` (técnicas + gerador), `GET /prompts/historico` (lista de prompts salvos),
  `POST /prompts/<id>/excluir`.
- Técnicas (contexto, exemplos, passo a passo, formato) podem virar model `Tecnica` + seed (opcional).

### Luis – Boas Práticas e Checklist (`/boas-praticas`)
- Model `ItemChecklist` (texto, ordem) e `RespostaChecklist` (projeto, itens marcados, percentual, data).
- Form `ChecklistForm` (nome do projeto + checkboxes) – mantém a barra de progresso em JS.
- Rotas: `GET/POST /boas-praticas`, `GET /boas-praticas/historico` (avaliações salvas com %).
- Itens atuais do checklist no `seed.py`.

### Murilo – Contato/Sugestões + qualidade
- Model `Mensagem` (nome, email, assunto, texto, criado_em).
- Form `ContatoForm` (Email validator, TextAreaField com Length).
- Rotas: `GET/POST /contato`, `GET /contato/mensagens` (lista recebida).
- Páginas de erro 404/500 (`errorhandler`) com log do erro.
- Seção **Guia do usuário** do README (com prints).

**Totais:** ~15 rotas (mín. 5), 5–6 models (mín. 3), 4 forms (mín. 2), log configurado. ✔

## Fluxo de trabalho no Git
1. Jorge sobe a base na `main` e adiciona os 4 como colaboradores.
2. Cada um: `git checkout -b feat/<nome-da-area>`, trabalha só na sua pasta + templates + seu trecho do `seed.py`.
3. Pull Request para `main`; outra pessoa revisa e faz merge.
4. Cada um escreve no README a descrição da sua parte (ou manda para o Jorge).
5. Jorge faz o deploy final no PythonAnywhere e entrega os dois links.

## Convenções
- Usar `{% extends "base.html" %}` em todo template e `url_for` em links.
- Mensagens ao usuário via `flash()`; mostrar erros do form no template.
- Toda ação de criar/editar/excluir registra `current_app.logger.info(...)`.
- Criar tabelas com `db.create_all()` dentro do app context (já feito no `create_app`).
