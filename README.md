# Agenda de Contatos

Aplicação CRUD simples de agenda de contatos, com back-end em Python (Flask) e Postgres via Docker, e front-end em HTML/CSS/JavaScript.

## Funcionalidades

- Cadastrar novo contato
- Listar / pesquisar contatos (por nome, telefone ou e-mail)
- Atualizar contato existente
- Apagar contato

## Tecnologias

- **Back-end:** Python, Flask, psycopg (driver PostgreSQL)
- **Banco de dados:** PostgreSQL 16, rodando em container Docker
- **Front-end:** HTML, CSS e JavaScript puro (sem frameworks), consumindo a API via `fetch`

## Estrutura do projeto

```
.
├── app.py                 
 (rotas CRUD)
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
