def finalizar_servico(servicos):
    em_andamento = []

    for s in servicos:
        if s["status"] == "Em andamento":
            em_andamento.append(s)

    if len(em_andamento) == 0:
        print("Não existe nenhum serviço em andamento")
        return

    print("\n--- SERVIÇOS EM ANDAMENTO ---")
    for s in em_andamento:
        print(f"Código: {s['codigo']} | {s['descricao']} | Placa: {s['placa']} | R$ {s['valor']:.2f}")

    finalizar_atendimento = input("\nDeseja finalizar um serviço?\n('S' para sim, 'N' para voltar ao menu): ").strip().upper()
    if finalizar_atendimento != "S":
        return

    try:
        finalizar_codigo = int(input("Digite o código do serviço: "))
    except ValueError:
        print("Código inválido, digite somente números")
        return

    for s in servicos:
        if s["codigo"] == finalizar_codigo:
            if s["status"] == "Finalizado":
                print("Este serviço já está concluído e não pode ser finalizado novamente!")
                return

            data_conclusao = input("Data de conclusão (apenas números, ex: 11122026): ").strip()
            while len(data_conclusao) != 8 or not data_conclusao.isdigit():
                print("Data inválida! Digite exatamente 8 números.")
                data_conclusao = input("Data de conclusão: ").strip()

            # O faturamento é calculado pelo status, então mudar para "Finalizado" já atualiza o faturamento da oficina
            s["status"] = "Finalizado"
            s["data_conclusao"] = data_conclusao
            print(f"\nServiço {finalizar_codigo} finalizado com sucesso!")
            return

    print("Serviço não encontrado!")