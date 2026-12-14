import os

def consultar_servicos(veiculos, servicos):
    
    os.system("cls" if os.name == "nt" else "clear") 
    print("\n===== CONSULTA DE SERVIÇOS =====")
   
    if len(veiculos)==0:
        print("Não existe nenhum veículo cadastrado")
        return()
    print("Veículos cadastrados:")

    for veiculo in veiculos:
        print (f"Placa: {veiculo['placa']}")

    consulta_placa = input("\nDigite a placa do veículo: ").strip().upper()
    carro_encontrado = None

    for veiculo in veiculos:
        if veiculo ['placa'] == consulta_placa:
            carro_encontrado = veiculo
            break
    if carro_encontrado is None:
        print("Carro não cadastrado")
        return

    print("\n--- DADOS DO VEÍCULO ---")
    print (f"Código: {carro_encontrado['codigo']} | Marca: {carro_encontrado['marca']}| Modelo: {carro_encontrado['modelo']} | Ano: {carro_encontrado['ano']} | Placa: {carro_encontrado['placa']}")

    print("\n--- SERVIÇOS REGISTRADOS ---")
    encontrou_servico = False

    for s in servicos:
        if s["placa"].upper() == consulta_placa:
            encontrou_servico = True
            print(f"Código do Serviço: {s['codigo']}")
            print(f"Descrição: {s['descricao']}")
            print(f"Data de Entrada: {s['data_entrada']}")
            print(f"Valor: R$ {s['valor']:.2f}")
            print(f"Situação: {s['status']}")
            # Exibe data de conclusão caso já tenha sido finalizado
            if s.get("data_conclusao"):
                print(f"Data de Conclusão: {s['data_conclusao']}")
            print("-" * 35)

    if not encontrou_servico:
        print("Nenhum serviço registrado para este veículo.")