import os

def listar_veiculos(veiculos):
   
    os.system("cls" if os.name == "nt" else "clear")
    
    print("=== Veículos cadastrados ===")
    if not veiculos:
        print("Não existem veículos cadastrados!")
        return
    
    
    for veiculo in veiculos:
        print(f"{veiculos}")
        
#Precisa ser formatada a saída com base no cadastro de veículos

