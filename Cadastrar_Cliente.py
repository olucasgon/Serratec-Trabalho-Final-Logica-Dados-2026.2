import os 
## função para cadastrar_cliente
def cadastrar_cliente(clientes, codigo_cliente):
    
    while True:
        os.system("cls" if os.name == "nt" else "clear") 
        print("\n===== CADASTRO DE CLIENTE =====")

        # Solicitar o nome do cliente e remove espaços
        nome = input("Nome completo: ").strip()

        # Verificar se o nome foi preenchido, enquanto estiver vazio, solicita novamente
        while nome == "":

            print("O nome não pode ficar vazio!")

            nome = input("Nome completo: ").strip()

        # Solicitar o telefone
        telefone = input("Telefone: ").strip()

        # Verificar se o telefone foi preenchido
        while telefone == "":

            print("O telefone é obrigatório!")

            telefone = input("Telefone: ").strip()

        # Solicitar o CPF do cliente
        cpf = input("CPF: ").strip()

        # Verificar se já existe algum cliente com o mesmo CPF
        # any() - percorre a lista e verifica se alguma condição é verdadeira
        while any(cliente["cpf"] == cpf for cliente in clientes):

            print("CPF já cadastrado!")

            cpf = input("Digite outro CPF: ").strip()

        # Criar um dict com os dados do cliente
        cliente = {
            "codigo":codigo_cliente,
            "nome":nome,
            "telefone":telefone,
            "cpf":cpf
        }

        # Adicionar o dict na lista de clientes
        clientes.append(cliente)

        print("\nCliente cadastrado com sucesso!")

        print(f"Código do cliente: {codigo_cliente}")

        # Incrementar o código para o próximo cadastro
        codigo_cliente += 1

        # Devolver o contador atualizado para main()
        continuar = input("\nDeseja cadastrar outro Cliente? (S/N): ").strip().upper()
        if continuar != "S":
            return codigo_cliente
