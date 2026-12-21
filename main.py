# main.py
from datetime import datetime

import lib
import rich.console

console = rich.console.Console()


def validar_data(valor):
    try:
        data = datetime.strptime(valor, "%d/%m/%Y").date()
    except ValueError:
        return None

    if data.strftime("%d/%m/%Y") != valor:
        return None
    return data


def formatar_data(data):
    return data.strftime("%d/%m/%Y")


def main():
    conn = lib.conectar()
    try:
        while True:
            console.print("[bold green]\nSistema de Academia[/bold green]")
            console.print("1.[green] Cadastrar Aluno[/green]")
            console.print("2.[green] Listar Alunos[/green]")
            console.print("3.[green] Cadastrar Treino[/green]")
            console.print("4.[green] Listar Treinos[/green]")
            console.print("5.[green] Consultar Treinos por Aluno[/green]")
            console.print("6.[green] Alterar séries e repetições do Treino[/green]")
            console.print("7.[red] Excluir Treino[/red]")
            console.print("8.[red] Remover Aluno[/red]")
            console.print("9.[bold red] Sair do sistema[/bold red]")

            escolha = input("Escolha uma opção: ")

            if escolha == '1':
                nome = input("\nNome do aluno: ")
                plano = input("Plano (Mensal/Trimestral/Anual): ")
                vencimento_texto = input("Data de vencimento (dd/mm/aaaa): ")
                vencimento = validar_data(vencimento_texto)
                if vencimento is None:
                    console.print(
                        "[red]Data inválida. Use o formato dd/mm/aaaa.[/red]"
                    )
                    continue
                lib.adicionar_aluno(conn, nome, plano, vencimento)
                console.print(
                    f"[green]Aluno '{nome}' cadastrado com sucesso![/green]"
                )

            elif escolha == '2':
                console.print("\n[bold green]Alunos cadastrados:[/bold green]")
                lista = lib.listar(conn)
                if not lista:
                    console.print("[red]Nenhum aluno cadastrado.[/red]")
                else:
                    for i, aluno in enumerate(lista, start=1):
                        console.print(
                            f"[cyan]{i}.[/cyan] {aluno[0]} - {aluno[1]} "
                            f"(Vencimento: [yellow]{formatar_data(aluno[2])}"
                            "[/yellow])"
                        )

            elif escolha == '3':
                aluno = input("\nNome do aluno: ")
                lista = lib.consultar_aluno(conn, aluno)
                if not lista:
                    console.print(
                        f"[red]Aluno {aluno} não encontrado. "
                        "Cadastre o aluno antes de adicionar um treino.[/red]"
                    )
                    continue
                exercicio = input("Exercício: ")
                series = input("Séries: ")
                repeticoes = input("Repetições: ")
                if lib.adicionar_treino(
                    conn, aluno, exercicio, series, repeticoes
                ):
                    console.print(
                        f"[green]Treino para '{aluno}' cadastrado "
                        "com sucesso![/green]"
                    )
                else:
                    console.print("[red]Aluno não encontrado.[/red]")

            elif escolha == '4':
                console.print("\n[bold green]Treinos cadastrados:[/bold green]")
                lista = lib.listar_treinos(conn)
                if not lista:
                    console.print("[red]Nenhum treino cadastrado.[/red]")
                    continue
                for i, treino in enumerate(lista, start=1):
                    console.print(
                        f"[cyan]{i}.[/cyan] {treino[0]} - {treino[1]} "
                        f"([yellow]{treino[2]} séries[/yellow] de "
                        f"[yellow]{treino[3]} repetições[/yellow])"
                    )

            elif escolha == '5':
                aluno = input("\nNome do aluno: ")
                lista = lib.consultar_treinos(conn, aluno)
                if not lista:
                    console.print(
                        "[red]Nenhum treino encontrado para esse aluno.[/red]"
                    )
                else:
                    console.print(
                        f"\n[bold green]Treinos de {aluno}:[/bold green]"
                    )
                    for treino in lista:
                        console.print(
                            f"- {treino[1]} "
                            f"([yellow]{treino[2]} séries[/yellow] de "
                            f"[yellow]{treino[3]} repetições[/yellow])"
                        )

            elif escolha == '6':
                aluno = input("\nNome do aluno: ")
                exercicio = input("Exercício a alterar séries e repetições: ")
                novas_series = input("Novas séries: ")
                novas_repeticoes = input("Novas repetições: ")
                if lib.alterar_treino(
                    conn,
                    aluno,
                    exercicio,
                    novas_series,
                    novas_repeticoes,
                ):
                    console.print("[green]Treino alterado com sucesso![/green]")
                else:
                    console.print("[red]Treino não encontrado.[/red]")

            elif escolha == '7':
                aluno = input("\nNome do aluno: ")
                exercicio = input("Exercício a excluir: ")
                if lib.excluir_treino(conn, aluno, exercicio):
                    console.print("[green]Treino excluído com sucesso![/green]")
                else:
                    console.print("[red]Treino não encontrado.[/red]")

            elif escolha == '8':
                nome = input("\nNome do aluno a remover: ")
                if lib.remover_aluno(conn, nome):
                    console.print(
                        f"[green]Aluno '{nome}' removido com sucesso![/green]"
                    )
                else:
                    console.print("[red]Aluno não encontrado.[/red]")

            elif escolha == '9':
                console.print(
                    "[bold red]\nSaindo do sistema... Até breve![/bold red]"
                )
                break

            else:
                console.print(
                    "[red]Opção inválida! Escolha novamente.[/red]"
                )
    finally:
        conn.close()

if __name__ == '__main__':
    main()
