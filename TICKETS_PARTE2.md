# DevIA – Parte 2: Tickets do time

> Cada ticket abaixo é **autocontido**: copie a seção inteira do seu ticket (incluindo o "Contexto comum")
> e cole na sua sessão do Claude.

---

## Contexto comum (cole junto com o seu ticket)

**Projeto:** DevIA – site sobre IA no fluxo de trabalho do desenvolvedor (Trabalho 1 de Desenvolvimento Web,
HTML + Bootstrap + JS). Páginas da Parte 1: Início, Comparativo de Modelos, Engenharia de Prompt,
Boas Práticas e Ética.

**Parte 2:** transformar o site em uma aplicação **Flask** com Jinja2, Flask-WTF, Flask-SQLAlchemy (SQLite),
python-dotenv e log para debug. Deploy no PythonAnywhere. Requisitos mínimos do app: 5 rotas, 3 models,
2 forms, log.

**Estrutura (a base já existe na `main`, criada pelo Jorge):**
```
app/
├── __init__.py        # create_app(): config, db, csrf, logging, registra TODOS os blueprints  (NÃO EDITAR)
├── config.py          # lê SECRET_KEY e DATABASE_URL do .env                                   (NÃO EDITAR)
├── extensions.py      # db = SQLAlchemy(); csrf = CSRFProtect()                                 (NÃO EDITAR)
├── main/              # rota "/"                                                              (Jorge)
├── modelos/           # Touchon
├── prompts/           # Theodoro
├── praticas/          # Luis
├── contato/           # Murilo
├── erros/             # Murilo
├── templates/
│   ├── base.html      # navbar + footer; blocos: title, content, scripts                       (NÃO EDITAR)
│   └── <blueprint>/   # templates de cada blueprint
└── static/css, static/js
seed.py                # chama seed() de cada blueprint                                        (NÃO EDITAR)
run.py
```

**Contrato de cada blueprint** (o esqueleto já existe, você só preenche):
- `app/<bp>/__init__.py` → cria `bp = Blueprint(...)` e faz `from . import routes, models`.
- `app/<bp>/routes.py` → rotas. O endpoint `index` **deve continuar existindo** (o navbar aponta para ele).
- `app/<bp>/models.py` → models com `from app.extensions import db`. As tabelas são criadas pelo
  `db.create_all()` no `create_app`.
- `app/<bp>/forms.py` → forms Flask-WTF (`FlaskForm`).
- `app/<bp>/seed.py` → função `seed()` que insere dados iniciais **só se a tabela estiver vazia**.
- Templates em `app/templates/<bp>/`, sempre com `{% extends "base.html" %}`.

**Regras:**
- Mexa **apenas** nos arquivos da sua pasta, nos seus templates, no seu JS/CSS (se precisar, crie `static/js/<bp>.js`)
  e na **sua seção do README** (entre os marcadores `<!-- <bp>:inicio -->` e `<!-- <bp>:fim -->`).
- Links sempre com `url_for(...)`; arquivos estáticos com `url_for('static', filename=...)`.
- Feedback ao usuário com `flash(msg, categoria)` (o `base.html` já exibe as mensagens, com categorias do Bootstrap:
  `success`, `danger`, `warning`, `info`).
- Em todo form: `{{ form.hidden_tag() }}` e exibição de `form.<campo>.errors`.
- Log: use `current_app.logger.info/debug/warning(...)` em toda criação, edição, exclusão e em validações que falharam.
- Mantenha o visual da Parte 1 (Bootstrap, mesmas classes). Textos em português.
- Rodar local: `python -m venv venv`, ativar o venv, `pip install -r requirements.txt`, copiar `.env.example` para `.env`,
  `python seed.py`, `python run.py`.

**Git:**
1. `git pull origin main`
2. `git checkout -b feat/<sua-area>`
3. Commits pequenos e descritivos (ex.: `feat(modelos): adiciona model ModeloIA`)
4. `git push -u origin feat/<sua-area>` → abrir Pull Request para `main` e pedir revisão a outro membro.

---

## Ticket 0 – Jorge: base do projeto (bloqueia os demais)

**Objetivo:** entregar uma base funcionando na `main` para que os 4 integrantes trabalhem em paralelo, sem tocar em
arquivos em comum.

**Tarefas:**
1. Criar o repositório no GitHub e adicionar Touchon, Theodoro, Luis e Murilo como colaboradores.
2. `.gitignore`: `venv/`, `.env`, `*.db`, `instance/`, `logs/`, `__pycache__/`.
3. `requirements.txt`: Flask, Flask-SQLAlchemy, Flask-WTF, python-dotenv, email-validator.
4. `.env.example` com `SECRET_KEY=troque-isto` e `DATABASE_URL=sqlite:///devia.db`.
5. `app/config.py` com `load_dotenv()` e as variáveis acima.
6. `app/extensions.py` com `db` e `csrf`.
7. `app/__init__.py` com `create_app()`:
   - inicializa `db` e `csrf`;
   - **logging**: `RotatingFileHandler('logs/app.log', maxBytes=1MB, backupCount=5)` + console, formato
     `%(asctime)s [%(levelname)s] %(name)s: %(message)s`, nível DEBUG; criar a pasta `logs/` se não existir;
   - `@app.before_request` que loga método, caminho e IP;
   - registra os blueprints `main`, `modelos` (`/modelos`), `prompts` (`/prompts`), `praticas` (`/boas-praticas`),
     `contato` (`/contato`) e `erros`;
   - `db.create_all()` dentro do `app_context()`.
8. Mover `css/` e `js/` para `app/static/`. Dividir o `script.js` atual se necessário (o filtro da tabela, o gerador
   de prompt e o checklist podem ficar em arquivos separados por página, ou permanecer em um só se não atrapalhar).
9. `app/templates/base.html` com navbar e footer da Parte 1, **todos os links do navbar já apontando** para
   `main.index`, `modelos.index`, `prompts.index`, `praticas.index` e `contato.index`; área de `get_flashed_messages`;
   blocos `title`, `content` e `scripts`.
10. Blueprint `main` com `/` renderizando `main/index.html` (conteúdo do `index.html` da Parte 1).
11. **Esqueletos** de `modelos`, `prompts`, `praticas`, `contato` e `erros`: `__init__.py`, `routes.py` com `index`
    retornando um template "Em construção", e `models.py`, `forms.py` e `seed.py` vazios (`seed()` com `pass`).
12. `seed.py` na raiz: cria o app e chama `seed()` de cada blueprint.
13. `run.py`.
14. README com: preâmbulo (nome do grupo, integrantes, tabela de divisão de tarefas), seção "Organização da aplicação"
    (árvore de diretórios) e seção "Guia do usuário" com marcadores para cada área:
    `<!-- modelos:inicio --> <!-- modelos:fim -->`, e o mesmo para `prompts`, `praticas` e `contato`.
15. Avisar o time quando a base estiver na `main`.

**Ao final do projeto:** fazer merge dos PRs, deploy no PythonAnywhere (virtualenv, WSGI apontando para `create_app()`,
`.env` no servidor, `python seed.py`), revisar o README e entregar os links.

**Pronto quando:** `python run.py` sobe sem erros, todas as páginas do navbar abrem (mesmo que "em construção") e o
`logs/app.log` registra as requisições.

---

## Ticket 1 – Touchon: Comparativo de Modelos (`app/modelos/`)

**Objetivo:** a tabela de modelos de IA passa a vir do banco de dados, com cadastro, edição e exclusão.

**Model `ModeloIA`** (`app/modelos/models.py`):
| campo | tipo |
|---|---|
| id | Integer, PK |
| nome | String(80), obrigatório, único |
| empresa | String(80), obrigatório |
| ponto_forte | String(200), obrigatório |
| codigo_aberto | String(20): "Sim", "Não" ou "Parcialmente" |
| url_documentacao | String(200), opcional |
| criado_em | DateTime, default agora |

**Form `ModeloForm`** (`app/modelos/forms.py`): `nome` e `empresa` (StringField, DataRequired, Length),
`ponto_forte` (TextAreaField, DataRequired, Length max 200), `codigo_aberto` (SelectField com as 3 opções),
`url_documentacao` (URLField, Optional, URL), `submit`.

**Rotas** (prefixo `/modelos`):
- `GET /` → `index`: lista os modelos do banco na tabela da Parte 1 (manter `id="tabela-modelos"` e o campo de filtro
  em JS); botões Editar e Excluir por linha; botão "Novo modelo".
- `GET/POST /novo` → `novo`: cria um modelo; se o nome já existir, mostra erro no form.
- `GET/POST /<int:id>/editar` → `editar`: form preenchido (`obj=modelo`); 404 se o modelo não existir.
- `POST /<int:id>/excluir` → `excluir`: form pequeno com CSRF (não usar GET para excluir); pedir confirmação via JS
  (`confirm()`).

**Seed** (`app/modelos/seed.py`): GPT/OpenAI, Claude/Anthropic, Gemini/Google, Llama/Meta, Mistral/Mistral AI, com os
textos atuais do `modelos.html` da Parte 1.

**Templates:** `templates/modelos/index.html` e `templates/modelos/form.html` (o mesmo template serve para novo e editar).

**Log:** criação, edição e exclusão (com id e nome) e form inválido (`warning` com os erros).

**README:** seção entre `<!-- modelos:inicio -->` e `<!-- modelos:fim -->` explicando como listar, filtrar, cadastrar,
editar e excluir modelos.

**Pronto quando:** o CRUD completo funciona, o filtro continua funcionando, `python seed.py` popula os 5 modelos e o
PR está aberto.

---

## Ticket 2 – Theodoro: Engenharia de Prompt (`app/prompts/`)

**Objetivo:** as técnicas passam a vir do banco e o gerador de prompt passa a ser um form processado no servidor, com
histórico salvo.

**Models** (`app/prompts/models.py`):
- `Tecnica`: id, ordem (Integer), titulo (String 100), descricao (Text), exemplo (Text).
- `Prompt`: id, linguagem (String 50), tarefa (String 300), nivel_detalhe (String 20), texto_gerado (Text),
  criado_em (DateTime).

**Form `PromptForm`:** `linguagem` (SelectField: Python, JavaScript, Java, C, C#, outras), `tarefa` (TextAreaField,
DataRequired, Length 5–300), `nivel_detalhe` (RadioField: "Só o código", "Código comentado", "Passo a passo"),
`submit`.

**Rotas** (prefixo `/prompts`):
- `GET/POST /` → `index`: mostra as técnicas (accordion da Parte 1, agora em loop Jinja sobre `Tecnica`, ordenadas por
  `ordem`) e o form. No POST válido: monta o texto do prompt em uma função Python (`gerar_texto(linguagem, tarefa,
  nivel)`), salva o `Prompt`, faz `flash` e exibe o resultado (com botão "Copiar" em JS usando
  `navigator.clipboard`).
- `GET /historico` → `historico`: lista os prompts salvos (mais recentes primeiro).
- `POST /<int:id>/excluir` → `excluir`: com CSRF; 404 se não existir.

**Remover** do JS o handler antigo de `#form-prompt`, ou criar `static/js/prompts.js` só com o botão copiar
(combinar com o Jorge se o código estiver no `script.js` comum).

**Seed:** as 4 técnicas atuais (Dê contexto, Mostre exemplos, Peça passo a passo, Defina o formato da resposta), com os
exemplos do `prompts.html` da Parte 1.

**Log:** prompt gerado (linguagem e tamanho do texto), exclusão e form inválido.

**README:** seção entre `<!-- prompts:inicio -->` e `<!-- prompts:fim -->`.

**Pronto quando:** gerar um prompt salva no banco e ele aparece no histórico, a exclusão funciona e o PR está aberto.

---

## Ticket 3 – Luis: Boas Práticas e Checklist (`app/praticas/`)

**Objetivo:** o checklist passa a vir do banco e cada avaliação feita pelo usuário fica salva, com percentual.

**Models** (`app/praticas/models.py`):
- `ItemChecklist`: id, ordem (Integer), texto (String 200).
- `Avaliacao`: id, projeto (String 100), percentual (Integer), criado_em (DateTime), relação many-to-many com
  `ItemChecklist` (tabela associativa `avaliacao_item`) guardando os itens marcados.

**Form `ChecklistForm`:** `projeto` (StringField, DataRequired, Length max 100), `itens`
(`SelectMultipleField(coerce=int)` renderizado como checkboxes – usar widget `ListWidget` + `CheckboxInput`), cujas
`choices` vêm do banco na rota; `submit`.

**Rotas** (prefixo `/boas-praticas`):
- `GET/POST /` → `index`: conteúdo estático da Parte 1 (ciclo de vida e ética) + checklist com o form. Manter
  `id="checklist"` e a barra de progresso em JS (`#barra`) atualizando em tempo real. No POST: calcular o percentual
  no servidor, salvar a `Avaliacao`, `flash` com o resultado (verde se 100%, amarelo se menos).
- `GET /historico` → `historico`: tabela de avaliações (projeto, data, %, itens marcados), mais recentes primeiro.
- `GET /<int:id>` → `detalhe`: mostra quais itens foram ou não marcados naquela avaliação.

**Seed:** os 4 itens atuais (Entendi o que o código faz, Testei o código, Não expus dados sensíveis, Passou por revisão).

**Log:** avaliação salva (projeto e %), form inválido.

**README:** seção entre `<!-- praticas:inicio -->` e `<!-- praticas:fim -->`.

**Pronto quando:** salvar uma avaliação aparece no histórico com o percentual correto, a barra JS continua funcionando
e o PR está aberto.

---

## Ticket 4 – Murilo: Contato/Sugestões e páginas de erro (`app/contato/`, `app/erros/`)

**Objetivo:** criar uma página nova de contato, em que o visitante sugere conteúdo ou novos modelos, e páginas de
erro personalizadas.

**Model `Mensagem`** (`app/contato/models.py`): id, nome (String 100), email (String 120), assunto (String 30:
"Sugestão de conteúdo", "Novo modelo de IA", "Erro no site", "Outro"), texto (Text), lida (Boolean, default False),
criado_em (DateTime).

**Form `ContatoForm`:** `nome` (DataRequired, Length 2–100), `email` (DataRequired, Email), `assunto` (SelectField),
`texto` (TextAreaField, DataRequired, Length 10–1000), `submit`.

**Rotas** (prefixo `/contato`):
- `GET/POST /` → `index`: form; no POST válido salva, faz `flash("Mensagem enviada!")` e redireciona (padrão
  Post/Redirect/Get).
- `GET /mensagens` → `mensagens`: lista as mensagens, com filtro opcional por assunto via query string
  (`?assunto=...`) e destaque para as não lidas.
- `POST /mensagens/<int:id>/lida` → `marcar_lida`: alterna lida/não lida (com CSRF).

**Erros** (`app/erros/`): no `routes.py`, `@bp.app_errorhandler(404)` e `@bp.app_errorhandler(500)` renderizando
`templates/erros/404.html` e `500.html` (estendendo `base.html`, com botão "Voltar ao início"). Logar
`warning` para 404 (com a URL) e `error` para 500 (com `exc_info=True`). Em 500, fazer `db.session.rollback()`.

**Seed:** 2 ou 3 mensagens de exemplo (opcional).

**Log:** mensagem recebida (id e assunto, **sem** logar o e-mail completo), mudança de status e form inválido.

**README:** seção entre `<!-- contato:inicio -->` e `<!-- contato:fim -->`. No fim do projeto, revisar o Guia do
usuário inteiro para que tenha um tom único (só formatação, sem reescrever a parte dos outros).

**Pronto quando:** o envio salva e aparece em `/contato/mensagens`, uma URL inexistente mostra a página 404 e o log
registra, e o PR está aberto.
