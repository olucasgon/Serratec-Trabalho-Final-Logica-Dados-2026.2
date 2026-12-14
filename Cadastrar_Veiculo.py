import os

def cadastrar_veiculo(clientes, veiculos, codigo_veiculo):
   while True:
        os.system("cls" if os.name == "nt" else "clear") 
        print("\n===== CADASTRO DE VEÍCULO ======")

        # Verificar se existe algum cliente cadastrado, se a lista estiver vazia, não permite cadastrar veículos novos
        if len(clientes) == 0:
            print("Cadastre um cliente antes de cadastrar um veículo!")
            return codigo_veiculo

        # Apresentar os clientes cadastrados
        print("\nClientes cadastrados:")

        # Percorrer a lista clientes
        for cliente in clientes:

            # Exibir o código e o nome do cliente
            print(f"Código: {cliente['codigo']} | Nome: {cliente['nome']}")

        # Solicitar o código do cliente responsável pelo veículo
        codigo = int(input("\nCódigo do cliente responsável: "))

        # Procurar o cliente correspondente ao código informado
        cliente_encontrado = None

        for cliente in clientes:

            # Comparar o código informado com o código de cada cliente
            if cliente["codigo"] == codigo:

                # Caso encontre, armazenar
                cliente_encontrado = cliente
                break

        # Verificar se o código informado pertence a algum cliente
        if cliente_encontrado is None:
            print("Cliente não encontrado!")
            return codigo_veiculo

        # Cadastrando veículo
        marca = input("Marca: ").strip()
        modelo = input("Modelo: ").strip()
        ano = input("Ano de fabricação: ")

        # Verificar se o ano contém apenas números e se está dentro de um intervalo válido
        # *1886 foi o ano de lançamento do primeiro carro
        while not ano.isdigit() or int(ano) < 1886 or int(ano) > 2026:
            print("Ano inválido!")
            ano = input("Digite novamente o ano: ")

        # Converter para maiusculo as letras da placa, números não tem upper ou lower, é só comparar
        placa = input("Placa: ").strip().upper()

        # Verificar se a placa já está cadastrada
        while any(veiculo["placa"] == placa for veiculo in veiculos):

            print("Essa placa já está cadastrada!")

            placa = input("Digite outra placa: ").strip().upper()

        # Criar um dict com os dados do veículo
        veiculo = {
            "codigo":codigo_veiculo,
            "codigo_cliente":codigo,
            "marca":marca,
            "modelo":modelo,
            "ano":int(ano),
            "placa":placa
        }

        veiculos.append(veiculo)

        print("\nVeículo cadastrado com sucesso!")
        print(f"Código do veículo: {codigo_veiculo}")

        # Incrementar o código 
        codigo_veiculo += 1

        
        # Devolver o contador atualizado para o menu
        continuar = input("\nDeseja cadastrar outro veiculo? (S/N): ").strip().upper()
        if continuar != "S":
            return codigo_veiculo
