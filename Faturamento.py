def faturamento(servicos_registrados):
    qtd_servicos = len(servicos_registrados)
    qtd_andamento = 0
    qtd_finalizados = 0
    valor_andamento = 0.0
    valor_finalizados = 0.0

    for servico in servicos_registrados:
        situacao = servico["status"] 
        if situacao == "Em andamento":
            qtd_andamento += 1
            valor_andamento += servico["valor"]
        elif situacao == "Finalizado":
            qtd_finalizados +=1
            valor_finalizados += servico["valor"]
#exibe apenas o faturamento dos serviços concluidos
    faturamento_total = valor_finalizados 

    print("\n =-=-RELATÓRIO DE FATURAMENTO -=-=" )
    print(f"Total de serviços registrados: {qtd_servicos}")
    print(f"Serviços em andamento: {qtd_andamento}")
    print(f"Serviços finalizados: {qtd_finalizados}")
    print("=-=-=" * 9)
    print(f"Valor total dos serviços finalizados R$ {valor_finalizados:.2f}")
    print(f"Valor total dos serviços em andamento: R$ {valor_andamento:.2f}")
    print(f"Faturamento total: R$ {faturamento_total:.2f}")
    print("=-=-=" * 9)


#     #tEste da def
# teste = [
#     {"descricao": "Troca de óleo", "valor": 180.00, "status": "Finalizado"},
#     {"descricao": "Alinhamento", "valor": 100.00, "status": "Em andamento"},
#     {"descricao": "Revisão completa", "valor": 450.00, "status": "Finalizado"},
# ]

# faturamento(teste)