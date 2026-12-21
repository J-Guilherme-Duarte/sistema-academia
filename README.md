![Python](https://img.shields.io/badge/Python-3-blue)
![CLI](https://img.shields.io/badge/Interface-Rich%20CLI-green)
![Persistência](https://img.shields.io/badge/Dados-PostgreSQL-blue)
![Status](https://img.shields.io/badge/status-concluded-brightgreen)

# Sistema de Academia // Projeto Adaptado para uso de banco de dados local

O sistema permite cadastrar, listar, consultar, alterar e remover alunos e fichas de treino, com persistência de dados em **PostgreSQL**.

## Funcionalidades

- **Cadastrar aluno:** Registro de nome, plano (`Mensal`, `Trimestral`, `Anual`) e data de vencimento.
- **Listar alunos:** Exibição de todos os alunos cadastrados e suas respectivas datas de vencimento.
- **Remover aluno:** Exclusão de aluno pelo nome (busca *case-insensitive*).
- **Cadastrar treino:** Vinculação de exercício, séries e repetições a um aluno já existente.
- **Listar treinos:** Exibição completa dos treinos registrados.
- **Consultar treinos por aluno:** Filtro de todos os exercícios associados a um aluno específico.
- **Alterar treino:** Atualização de séries e repetições de um exercício existente.
- **Excluir treino:** Remoção de um exercício específico da ficha de um aluno.

## Requisitos

- **Python 3.x**
- **Rich** (biblioteca para formatação colorida no terminal)
- **psycopg2-binary** (cliente PostgreSQL)
- **python-dotenv** (carregamento das variáveis de ambiente)
- **PostgreSQL** (banco de dados)

## Estrutura do Projeto

```text
sistema-academia/
├── main.py          # Menu principal, interface com Rich e interação com o usuário
├── lib.py           # Conexão e funções de acesso ao PostgreSQL
├── schema.sql       # Estrutura das tabelas alunos e treinos
├── .env.example     # Modelo da variável DATABASE_URL
├── requirements.txt # Dependências Python
└── README.md
```

## Como Executar o Projeto

1. Clone o repositório:
```bash
git clone https://github.com/J-Guilherme-Duarte/sistema-academia.git
```


2. Acesse a pasta do projeto:
```bash
cd sistema-academia
git checkout versao-postgresql
```

3. Crie um ambiente virtual e instale as dependências:
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

4. Copie `.env.example` para `.env` e configure `DATABASE_URL` com os dados do seu PostgreSQL.

5. Crie as tabelas no banco:
```bash
psql -U usuario -d academia_db -f schema.sql
```

6. Execute o sistema:
```bash
python main.py
```

## Conceitos Aplicados

- Lógica de programação e estruturas de repetição/decisão
- Modularização de código em Python (`main.py` e `lib.py`)
- Manipulação de matrizes (listas de listas) e *list comprehension*
- Persistência de dados com PostgreSQL e `psycopg2`
- Estilização de interface em linha de comando (CLI) com `rich`

## Autor

- José Guilherme Duarte da Silva
