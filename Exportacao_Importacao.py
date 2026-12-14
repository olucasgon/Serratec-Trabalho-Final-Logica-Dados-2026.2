import json, csv

def exportar_json(clientes, veiculos, servicos):
    
    dados = {"clientes": clientes, "veiculos": veiculos, "servicos": servicos }  
    
    texto = json.dumps(dados, ensure_ascii=False, indent=4)
    
    with open("dados.json", "w", encoding="utf-8") as arquivos:
        arquivos.write(texto)
        
    print("Cadastros e serviços salvos em dados.json!")
        
def importar_json(clientes, veiculos, servicos):
    try:
        with open("dados.json", "r", encoding="utf-8") as arquivo:
            texto = arquivo.read()
    
            dados = json.loads(texto)

            for cliente in dados["clientes"]:
                clientes.append(cliente)
            for veiculo in dados["veiculos"]:
                veiculos.append(veiculo)
            for servico in dados["servicos"]:
                servicos.append(servico)
                
    except FileNotFoundError:
            print("Arquivo dados.json não encontrado!")
            return

def importar_csv(clientes, codigo_cliente):
    try:
        with open("clientes.csv", "r", encoding="utf-8", newline="") as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                cpf_existe = False
                for cliente in clientes:
                    if cliente["cpf"] == linha["cpf"]:
                        cpf_existe = True

                if linha["nome"] == "" or linha["telefone"] == "" or cpf_existe:
                    print("Linha ignorada:", linha['nome'])
                    continue

                cliente = {
                    "codigo": codigo_cliente,
                    "nome": linha["nome"],
                    "telefone": linha["telefone"],
                    "cpf": linha["cpf"]
                }
                clientes.append(cliente)
                codigo_cliente += 1
                print("Cliente importado:", linha['nome'])

    except FileNotFoundError:
        print("Arquivo clientes.csv não encontrado!")
    except KeyError:
        print("O CSV precisa ter o cabeçalho: nome,telefone,cpf")

    return codigo_cliente


def menu_importar_exportar(clientes, veiculos, servicos, codigo_cliente, codigo_veiculo):
    print("1 - Exportar cadastros e serviços (JSON)")
    print("2 - Importar cadastros e serviços (JSON)")
    print("3 - Importar clientes (CSV)")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        exportar_json(clientes, veiculos, servicos)
    elif opcao == "2":
        importar_json(clientes, veiculos, servicos)
        codigo_cliente = len(clientes) + 1
        codigo_veiculo = len(veiculos) + 1
    elif opcao == "3":
        codigo_cliente = importar_csv(clientes, codigo_cliente)
    else:
        print("Opção inválida!")

    return codigo_cliente, codigo_veiculo