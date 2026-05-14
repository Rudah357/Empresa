import os, banco
import funcoes_cliente as fc

def limpar():
    os.system("cls" if os.name == "nt" else "clear")
def back():
    input("\n0 --> Back: ")

def iniciar_sistema():
    banco.criar_tabela()

    while True:
        limpar()
        print("----- Sistema de gestão 1.0 -----\n")
        print("1- Novo cliente")
        print("2- Listar clientes")
        print("3- Atualizar e-mail")
        print("4- Excluir cliente")
        print("0- Sair\n")
        print("----------------------------------")
        opcao = input("\nEscolha um opção: ")
        limpar()

        match opcao:
            case "1":
                limpar()
                fc.cadastrar_cliente()
            case "2":
                limpar()
                fc.listar_clientes()
            case "3":
                limpar()
                fc.atualizar_email()
            case "4":
                limpar()
                fc.excluir_cliente()
            case "0":
                print("Desligando sistema...")
                break
            case _:
                print("ERRO: Opção inválida!")
        
        if opcao != 0:
            back()

if __name__ == "__main__":
    iniciar_sistema()