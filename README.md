Agenda de Contatos

Aplicação CRUD simples de agenda de contatos, com back-end em Python (Flask) e Postgres via Docker, e front-end em HTML/CSS/JavaScript.

Funcionalidades

- Cadastrar novo contato
- Listar / pesquisar contatos
- Atualizar contato existente
- Apagar contato

Tecnologias

- Back-end: Python, Flask, psycopg (driver PostgreSQL)
- Banco de dados: PostgreSQL 16, rodando em container Docker
- ront-end: HTML, CSS e JavaScript

Estrutura do projeto

```
.
├── app.py                 
├── docker-compose.yml     
 container Postgres
├── requirements.txt       
 Python
├── .env.example           
variáveis de ambiente
├── static/
│   ├── script.js          
front-end (fetch para a API)
│   └── style.css
└── templates/
    └── index.html
```
