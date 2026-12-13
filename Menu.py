def menu(): #tentar aplicas
# Menu
    while True:
        os.system("cls" if os.name == "nt" else "clear")

        print("=========================")
        print("     OFICINA MECANICA    ")
        print("=========================")
        print("1 - Cadastro de Cliente")
        print("2 - Cadastro de Veículo")
        print("3 - Registrar Serviço")
        print("4 - Consultar Serviços")
        print("5 - Finalizar Serviço")
        print("6 - Faturamento")
        print("0 - Sair do Programa")
        print("=========================")

        try:
            opcao = int(input("Escolha uma opção: ").strip())

            if opcao < 1 or opcao > 7:
                raise ValueError("Opção inválida, digite uma nova opção.")

            match opcao:
                case 1:
                    codigo_cliente = cadastrar_cliente(
                        clientes,codigo_cliente
                    )

                case 2:
                    codigo_veiculo = cadastrar_veiculo(
                         clientes, veiculos, codigo_veiculo
                    )

                case 3:
                    #registrar serviço

                case 4:
                    #consultar serviço

                case 5:
                    #finalizar serviço

                case 6:
                    #finalização_serviço

                case 7:
                    #faturamento

                case 0:
                    print("\nEncerrando o sistema da Oficina Mecanica. Até logo!")
                    break
                    

                
        except ValueError:
            print("\nEntrada inválida! Digite apenas um número inteiro entre 1 e 7.")
            input("Pressione ENTER para tentar novamente...")