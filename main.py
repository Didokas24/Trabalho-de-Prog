gestor=Gestor()
while True: #Para poder repetir o menu até que o usuário escolha sair
    try:
        print("=" * 54)
        print("  Plataforma de Motorização de Indicadores de Saúde  ")
        print("=" * 54)
        lista = [
            "Carregar datasets",
            "Listar países",
            "Consultar indicadores de um país / ano",
            "Comparar indicadores entre países",
            "Criar meta de saúde",
            "Listar metas",
            "Editar meta",
            "Apagar meta",
            "Visualizar países que cumprem uma meta selecionada",
            "Sair",
        ]

        for i in range(1, 11):
            print(f"{i} - {lista[i - 1]}")
        print("=" * 54)

        escolha = int(input("Escolha uma opção: "))

        if escolha == 1:
            print("Carregue os datasets")
            quantos = int(input("Quantos datasets deseja carregar? "))
        elif escolha == 2:
            print("Listar países")
        elif escolha == 3:
            print("Consultar indicadores de um país / ano")
        elif escolha == 4:
            print("Comparar indicadores entre países")
        elif escolha == 5:
            print("Criar meta de saúde")
        elif escolha == 6:
            print("Listar metas")
        elif escolha == 7:
            print("Editar meta")
        elif escolha == 8:
            print("Apagar meta")
        elif escolha == 9:
            print("Visualizar países que cumprem uma meta selecionada")
        elif escolha == 10:
            print("Sair do programa...")
            break
        else:
            print("Opção inválida. Por favor, digite um número de 1 a 10.")
    except ValueError:
        print("Opção inválida. Por favor, digite um número de 1 a 10.")