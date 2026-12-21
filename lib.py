# lib.py
import os

import psycopg2
from dotenv import load_dotenv


def conectar():
    load_dotenv()
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        raise RuntimeError(
            "A variável DATABASE_URL não foi definida. "
            "Configure o arquivo .env antes de executar."
        )
    return psycopg2.connect(database_url)

# Funções de Alunos

#essa funcao adiciona um novo aluno no banco
def adicionar_aluno(conn, nome, plano, vencimento):
    with conn.cursor() as cursor:
        cursor.execute(
            "INSERT INTO alunos (nome, plano, vencimento) VALUES (%s, %s, %s)",
            (nome, plano, vencimento),
        )
    conn.commit()

#essa funcao lista os alunos cadastrados
def listar(conn):
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT nome, plano, vencimento FROM alunos ORDER BY id"
        )
        return cursor.fetchall()

#essa funcao remove um aluno da matriz de alunos
def remover_aluno(conn, nome):
    with conn.cursor() as cursor:
        cursor.execute(
            "DELETE FROM alunos WHERE nome ILIKE %s",
            (nome,),
        )
        removido = cursor.rowcount > 0
    conn.commit()
    return removido

# Funções de Treinos

#essa funcao adiciona um novo treino no banco
def adicionar_treino(conn, aluno, exercicio, series, repeticoes):
    with conn.cursor() as cursor:
        cursor.execute(
            """
            INSERT INTO treinos (aluno_id, exercicio, series, repeticoes)
            SELECT id, %s, %s, %s
            FROM alunos
            WHERE nome ILIKE %s
            RETURNING id
            """,
            (exercicio, series, repeticoes, aluno),
        )
        inserido = cursor.fetchone() is not None
    conn.commit()
    return inserido

#essa funcao lista os treinos cadastrados
def listar_treinos(conn):
    with conn.cursor() as cursor:
        cursor.execute(
            """
            SELECT a.nome, t.exercicio, t.series, t.repeticoes
            FROM treinos AS t
            JOIN alunos AS a ON a.id = t.aluno_id
            ORDER BY t.id
            """
        )
        return cursor.fetchall()

#essa funcao consulta os treinos de um aluno especifico
def consultar_treinos(conn, aluno):
    with conn.cursor() as cursor:
        cursor.execute(
            """
            SELECT a.nome, t.exercicio, t.series, t.repeticoes
            FROM treinos AS t
            JOIN alunos AS a ON a.id = t.aluno_id
            WHERE a.nome ILIKE %s
            ORDER BY t.id
            """,
            (aluno,),
        )
        return cursor.fetchall()

#essa funcao consulta um aluno especifico
def consultar_aluno(conn, nome):
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT nome, plano, vencimento FROM alunos WHERE nome ILIKE %s",
            (nome,),
        )
        return cursor.fetchall()

#essa funcao altera as series e repeticoes de um treino ja cadastrado
def alterar_treino(
    conn, aluno, exercicio, novas_series, novas_repeticoes
):
    with conn.cursor() as cursor:
        cursor.execute(
            """
            UPDATE treinos AS t
            SET series = %s, repeticoes = %s
            FROM alunos AS a
            WHERE t.aluno_id = a.id
              AND a.nome ILIKE %s
              AND t.exercicio ILIKE %s
            RETURNING t.id
            """,
            (novas_series, novas_repeticoes, aluno, exercicio),
        )
        alterado = cursor.fetchone() is not None
    conn.commit()
    return alterado

#essa funcao exclui um treino cadastrado
def excluir_treino(conn, aluno, exercicio):
    with conn.cursor() as cursor:
        cursor.execute(
            """
            DELETE FROM treinos AS t
            USING alunos AS a
            WHERE t.aluno_id = a.id
              AND a.nome ILIKE %s
              AND t.exercicio ILIKE %s
            RETURNING t.id
            """,
            (aluno, exercicio),
        )
        excluido = cursor.fetchone() is not None
    conn.commit()
    return excluido

