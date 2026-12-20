# Ficheiro principal main.py que controla a execução da aplicação em consola através de menus[span_39](start_span)[span_39](end_span)
from gestor import Gestor

class Main:
    def __init__(self):
        self.gestor = Gestor()

    def mostrar_menu(self):
        print("\nCARBONO INCORPORADO DA ESTRUTURA")
        print("1 Carregar dados")
        print("2 Listar elementos")
        print("3 Consultar elemento")
        print("4 Carbono do cenário base")
        print("5 Criar cenário")
        print("6 Listar cenários")
        print("7 Editar cenário")
        print("8 Apagar cenário")
        print("9 Comparar cenário com o base")
        print("0 Sair")

    def executar(self):
        opcao_menu = ""
        while opcao_menu != "0":
            self.mostrar_menu()
            opcao_menu = input("Escolha uma opção: ").strip()

            if opcao_menu == "1":
                self.gestor.carregar_dados()
            elif opcao_menu == "2":
                self.gestor.listar_elementos()
            elif opcao_menu == "3":
                self.gestor.consultar_elemento()
            elif opcao_menu == "4":
                self.gestor.apresentar_base()
            elif opcao_menu == "5":
                self.gestor.criar_cenario()
            elif opcao_menu == "6":
                self.gestor.listar_cenarios()
            elif opcao_menu == "7":
                self.gestor.editar_cenario()
            elif opcao_menu == "8":
                self.gestor.apagar_cenario()
            elif opcao_menu == "9":
                self.gestor.comparar_cenario()
            elif opcao_menu == "0":
                print("A encerrar a aplicação. Até breve!")
            else:
                print("Opção inválida! Por favor, introduza um número entre 0 e 9.")

            if opcao_menu != "0":
                input("\nPrima Enter para voltar ao menu principal...")

if __name__ == "__main__":
    app = Main()
    app.executar()
