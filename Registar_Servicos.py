"""
Segui bem a formula do que fizemos no anterior do Hospital , como eu tinha ficado a frente de juntar tudo .
Já sabia mais ou menos a estrutura que seria feita caso houver alguma coisa que precise de mudança ou melhora ,só falar.

OBSERVAÇÃO :Tem que ser alinhado a geração dos códigos de cliente , veiculo e serviços. 
Trabalhando com a hipotese de que esses codigos estão sendo gerados com base no tamanhao da lista/dicionário
Esta sendo gerado aqui um dicionário com todas as informações solicitadas no pdf.
"""



import os


def registrar_servico(veiculos, servicos_registrados):
    # Tabela fixa de serviços conforme o enunciado
    catalogo_servicos = {
        1: {"descricao": "Troca de óleo", "valor": 180.00},
        2: {"descricao": "Alinhamento", "valor": 100.00},
        3: {"descricao": "Balanceamento", "valor": 80.00},
        4: {"descricao": "Revisão completa", "valor": 450.00},
        5: {"descricao": "Troca de pastilhas de freio", "valor": 250.00},
        6: {"descricao": "Diagnóstico eletrônico", "valor": 120.00},
    }

    while True:
        os.system("cls" if os.name == "nt" else "clear")# Limpeza de tela
        print("=== REGISTRAR SERVIÇO ===")

        # 1. Solicitar a placa do veículo
        placa = input("Digite a placa do veículo: ").strip().upper()

        # 2. Verificar se o veículo está cadastrado
        veiculo_encontrado = None
        for v in veiculos:
            if v["placa"].upper() == placa:
                veiculo_encontrado = v
                break

        if veiculo_encontrado is None:
            print(f"\nErro: Veículo com placa '{placa}' não está cadastrado!")
            input("Pressione ENTER para voltar ao menu...")
            return

        print(f"\nVeículo localizado: {veiculo_encontrado['marca']} {veiculo_encontrado['modelo']} ({placa})")

        # 3. Apresentar os serviços disponíveis
        print("\nServiços Disponíveis:")
        for codigo, dados in catalogo_servicos.items():
            print(f"{codigo} - {dados['descricao']} (R$ {dados['valor']:.2f})")

        # 4. Permitir selecionar o serviço desejado
        while True:
            try:
                opcao_servico = int(input("\nEscolha o número do serviço desejado (1 a 6): "))
                if opcao_servico not in catalogo_servicos:
                    raise ValueError("Opção inválida! Escolha um número entre 1 e 6.")
                break
            except ValueError as erro:
                print(f"Erro: {erro} Tente novamente.")

        # 5. Armazenar a data de entrada do veículo
        while True:
            try:
                data_entrada = input("Digite a data de entrada (apenas números, ex: 11122026): ").strip()
                if len(data_entrada) != 8 or not data_entrada.isdigit():
                    raise ValueError("Data inválida! Digite exatamente 8 números (ex: 11122026).")
                break
            except ValueError as erro:
                print(f"Erro: {erro} Tente novamente.")

        # 6 e 7. Gerar código único, valor e status "Em andamento"

        codigo_servico = len(servicos_registrados) + 1
        servico_escolhido = catalogo_servicos[opcao_servico]

        novo_servico = {
            "codigo": codigo_servico,
            "placa": placa,
            "descricao": servico_escolhido["descricao"],
            "data_entrada": data_entrada,
            "data_conclusao": None,
            "valor": servico_escolhido["valor"],
            "status": "Em andamento",
        }

        servicos_registrados.append(novo_servico)
        print(f"\nServiço #{codigo_servico} ({servico_escolhido['descricao']}) registrado com sucesso! Status: Em andamento.")

        # Permite registrar mais de um serviço seguido (inclusive no mesmo veículo)
        continuar = input("\nDeseja registrar outro serviço? (S/N): ").strip().upper()
        if continuar != "S":
            return
