from gestor import Gestor

gestor = Gestor("data")

while True:
    print("=" * 54)
    print(" Plataforma de Monitorização de Indicadores de Saúde ")
    print("=" * 54)
    print("1 - Carregar datasets")
    print("2 - Listar países")
    print("3 - Consultar indicadores de um país / ano")
    print("4 - Comparar indicadores entre países")
    print("5 - Criar meta de saúde")
    print("6 - Listar metas")
    print("7 - Editar meta")
    print("8 - Apagar meta")
    print("9 - Visualizar países que cumprem uma meta selecionada")
    print("10 - Sair")
    print("=" * 54)

    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        print("Digite um número de 1 a 10.")
        continue

    if opcao == 1:
        msg = gestor.carregar_datasets()
        print(msg)

    elif opcao == 2:
        paises = gestor.listar_paises()
        if len(paises) == 0:
            print("Nenhum país carregado. Executa primeiro a opção 1.")
        else:
            for pais in paises: 
                    print(pais)
    elif opcao == 3:
        pais = input("País: ")
        ano = int(input("Ano: "))
        dados = gestor.consultar_indicadores(pais, ano)
        if dados is None:
            print("País não encontrado.")
        else:
            print(dados["pais"], ano, "-> EV:", dados["esperanca_vida"], "| Despesa:", dados["despesa"], "| Médicos:", dados["medicos"])

    elif opcao == 4:
        p1 = input("País 1: ")
        p2 = input("País 2: ")
        ano = int(input("Ano: "))
        d1, d2 = gestor.comparar_paises(p1, p2, ano)
        print(d1)
        print(d2)

    elif opcao == 5:
        nome = input("Nome/Código: ")
        indicador = input("Indicador (esperanca_vida / despesa / medicos): ")
        valor = float(input("Valor objetivo: "))
        relacao = input("Relação (>, <, ==, >=, <=): ")
        gestor.criar_meta(nome, indicador, valor, relacao)
        print("Meta criada.")

    elif opcao == 6:
        metas = gestor.listar_metas()
        for i in range(len(metas)):
            print(i, "-", metas[i])

    elif opcao == 7:
        i = int(input("Índice da meta: "))
        nome = input("Novo nome/Código: ")
        indicador = input("Novo indicador: ")
        valor = float(input("Novo valor objetivo: "))
        relacao = input("Nova relação: ")
        gestor.editar_meta(i, nome, indicador, valor, relacao)

    elif opcao == 8:
        i = int(input("Índice da meta: "))
        gestor.apagar_meta(i)
        for m in gestor.listar_metas():
            print(m)

    elif opcao == 9:
        i = int(input("Índice da meta: "))
        ano = int(input("Ano: "))
        for pais, a, valor in gestor.visualizar_paises_cumprem_meta(i, ano):
            print(pais, a, valor)

    elif opcao == 10:
        break

    else:
        print("Opção inválida.")