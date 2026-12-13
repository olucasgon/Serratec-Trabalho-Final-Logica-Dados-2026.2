import os

from Cadastrar_Cliente import cadastrar_cliente
from Cadastrar_Veiculo import cadastrar_veiculo
from Registar_Servicos import registrar_servico
from Listar_veiculos import listar_veiculos
#falta ser criada a Consultar_Servicos.py
#falta ser criada a Finalizar_Servico.py
from Faturamento import faturamento
from Exportacao_Importacao import exportar_importar


def menu(): #tentar aplicas
    clientes = []
    veiculos = []
    servicos = []
    
    codigo_cliente = 1
    codigo_veiculo = 1
    
    while True:
        os.system("cls" if os.name == "nt" else "clear")  ##limpar a tela do terminal

        print("=========================")
        print("     OFICINA MECANICA    ")
        print("=========================")
        print("1 - Cadastro de Cliente")
        print("2 - Cadastro de Veículo")
        print("3 - Registrar Serviço")
        print("4 - Listar Veículos")
        print("5 - Consultar Serviços")
        print("6 - Finalizar Serviço")
        print("7 - Faturamento")
        print("8 - Exportar / Importar dados")
        print("0 - Sair do Programa")
        print("========================================")

        try:
            opcao = int(input("Escolha uma opção: ").strip())

            if opcao < 1 or opcao > 8:
                raise ValueError("Opção inválida, digite uma nova opção.")

            match opcao:
                case 1:
                    #Cadastrar cliente
                    codigo_cliente = cadastrar_cliente(
                        clientes,codigo_cliente
                    )

                case 2:
                    #Cadastrar veículo
                    codigo_veiculo = cadastrar_veiculo(
                         clientes, veiculos, codigo_veiculo
                    )

                case 3:
                    #Registrar serviço
                    registrar_servico(veiculos, servicos)

                case 4:
                    #Listar veículos
                    listar_veiculos(veiculos)
                    
                case 5:
                    #consultar serviço
                    #ainda falta ser criada

                case 6:
                    #finalizar serviço
                    #ainda falta ser criada
                case 7:
                    #faturamento
                    faturamento(servicos)
                
                case 8:
                    #exportar / importar dados
                     

                case 0:
                    print("\nEncerrando o sistema da Oficina Mecanica. Até logo!")
                    break
                    

                
        except ValueError:
            print("\nEntrada inválida! Digite apenas um número inteiro entre 1 e 7.")
            input("Pressione ENTER para tentar novamente...")