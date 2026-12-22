![Python](https://img.shields.io/badge/Python-3-blue)
![CLI](https://img.shields.io/badge/Interface-Rich%20CLI-green)
![Persistência](https://img.shields.io/badge/Dados-CSV-orange)
![Status](https://img.shields.io/badge/status-concluded-brightgreen)

# Sistema de Academia // Projeto Final Introdução à Programação

Projeto final da disciplina de **Introdução à Programação** no **IFRN**, simulando um sistema de gerenciamento de academia via terminal com interface estilizada pela biblioteca **Rich**.

O sistema permite cadastrar, listar, consultar, alterar e remover alunos e fichas de treino, com persistência de dados em arquivos **CSV**.

> **Nota:** Esta branch (`main`) contém a versão original do projeto utilizando arquivos **CSV**. Para ver a versão adaptada com banco de dados **PostgreSQL**, vá para a branch [`versao-postgresql`](https://github.com/J-Guilherme-Duarte/sistema-academia/tree/versao-postgresql).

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

## Estrutura do Projeto

```text
sistema-academia/
├── main.py          # Menu principal, interface com Rich e interação com o usuário
├── lib.py           # Funções de manipulação de alunos, treinos e leitura/escrita em CSV
├── alunos.csv       # Base de dados de alunos (já inclui dados de exemplo)
├── treinos.csv      # Base de dados de treinos (já inclui dados de exemplo)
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
```

3. Instale a dependência necessária:
```bash
pip install rich
```

4. Execute o sistema:
```bash
python main.py
```

## Conceitos Aplicados

- Lógica de programação e estruturas de repetição/decisão
- Modularização de código em Python (`main.py` e `lib.py`)
- Manipulação de matrizes (listas de listas) e *list comprehension*
- Persistência de dados com o módulo nativo `csv`
- Estilização de interface em linha de comando (CLI) com `rich`

## Autor

- **Professor:** Demetrios Araujo Magalhaes Coutinho
- [José Guilherme Duarte da Silva](https://github.com/J-Guilherme-Duarte)
