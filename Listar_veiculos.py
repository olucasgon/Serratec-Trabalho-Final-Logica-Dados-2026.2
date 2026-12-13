import os

def listar_veiculos(veiculos):
   
    os.system("cls" if os.name == "nt" else "clear")
    
    print("=== Veículos cadastrados ===")
    if not veiculos:
        print("Não existem veículos cadastrados!")
        return
    
    
    for veiculo in veiculos:
        print(f"Código: {veiculo['codigo']} | Cliente: {veiculo['codigo_cliente']} | {veiculo['marca']} {veiculo['modelo']} | Ano: {veiculo['ano']} | Placa: {veiculo['placa']}")
        
#Precisa ser formatada a saída com base no cadastro de veículos

