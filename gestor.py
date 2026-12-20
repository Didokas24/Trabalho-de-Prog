from gestorDados import GestorDados
from meta import Meta


class Gestor:
    def __init__(self):
        # Lista de objetos do tipo Pais
        self._lista_paises = []
        # Lista de objetos do tipo Meta (guardadas por ordem de criação)
        self._lista_metas = []
        # Objeto auxiliar para ler os ficheiros CSV
        self._gestor_dados = GestorDados()

    def get_lista_paises(self):
        return self._lista_paises

    def get_lista_metas(self):
        return self._lista_metas

    # --- Funções auxiliares simples ---

    def _ordenar_paises(self):
        """Devolve uma nova lista de países ordenada alfabeticamente pelo nome."""
        copia = self._lista_paises[:]
        tamanho = len(copia)
        for i in range(tamanho):
            for j in range(i + 1, tamanho):
                if copia[i].get_nome().lower() > copia[j].get_nome().lower():
                    temp = copia[i]
                    copia[i] = copia[j]
                    copia[j] = temp
        return copia

    def _procurar_pais(self, termo):
        """Procura um país pelo nome ou código (sem diferenciar maiúsculas/minúsculas)."""
        texto = termo.strip().lower()
        for pais in self._lista_paises:
            if pais.get_nome().lower() == texto or pais.get_codigo().lower() == texto:
                return pais
        return None

    def _procurar_meta(self, nome_meta):
        """Procura uma meta pelo nome/código."""
        texto = nome_meta.strip().lower()
        for meta in self._lista_metas:
            if meta.get_nome().lower() == texto:
                return meta
        return None

    def _valor_indicador_ano(self, pais, indicador, ano):
        """Vai buscar o valor de um indicador num país e num ano (ou None se não existir)."""
        if indicador == "Esperança de vida":
            return pais.obter_valor_ano(pais.get_esperanca_vida(), ano)
        elif indicador == "Despesa":
            return pais.obter_valor_ano(pais.get_despesa(), ano)
        elif indicador == "Médicos":
            return pais.obter_valor_ano(pais.get_medicos(), ano)
        return None

    def _ler_float(self, mensagem):
        """Lê um número decimal com segurança."""
        while True:
            texto = input(mensagem).strip().replace(",", ".")
            try:
                return float(texto)
            except ValueError:
                print("Valor inválido. Introduza um número (ex: 80 ou 78.5).")

    def _ler_int(self, mensagem):
        """Lê um número inteiro com segurança."""
        while True:
            texto = input(mensagem).strip()
            try:
                return int(texto)
            except ValueError:
                print("Número inválido. Introduza um número inteiro.")

    def _escolher_indicador(self):
        """Permite escolher um dos 3 indicadores válidos."""
        opcoes = ["Esperança de vida", "Despesa", "Médicos"]
        while True:
            print("Escolha o indicador:")
            print("1 - Esperança de vida")
            print("2 - Despesa")
            print("3 - Médicos")
            escolha = self._ler_int("Opção: ")
            if escolha == 1:
                return opcoes[0]
            elif escolha == 2:
                return opcoes[1]
            elif escolha == 3:
                return opcoes[2]
            else:
                print("Opção inválida. Escolha 1, 2 ou 3.")

    def _escolher_relacao(self):
        """Permite escolher uma relação válida para a meta."""
        relacoes = ["maior", "menor", "igual", "maior ou igual", "menor ou igual"]
        while True:
            print("Escolha a relação:")
            print("1 - maior")
            print("2 - menor")
            print("3 - igual")
            print("4 - maior ou igual")
            print("5 - menor ou igual")
            escolha = self._ler_int("Opção: ")
            if 1 <= escolha <= 5:
                return relacoes[escolha - 1]
            else:
                print("Opção inválida. Escolha de 1 a 5.")

    # --- RF1 a RF9 ---

    def carregar_datasets(self):
        self._lista_paises = []
        ok_ev = self._gestor_dados.carregar_ficheiro_indicador(
            "data/esperanca_vida.csv", self._lista_paises, "esperanca"
        )
        ok_desp = self._gestor_dados.carregar_ficheiro_indicador(
            "data/despesa_saude.csv", self._lista_paises, "despesa"
        )
        ok_med = self._gestor_dados.carregar_ficheiro_indicador(
            "data/medicos.csv", self._lista_paises, "medicos"
        )

        if ok_ev and ok_desp and ok_med:
            print(f"Datasets carregados! Total de países: {len(self._lista_paises)}")
        else:
            print("Atenção: houve problemas ao carregar um ou mais ficheiros.")

    def listar_paises(self):
        if len(self._lista_paises) == 0:
            print("Ainda não há dados carregados. Escolha primeiro a opção 1.")
            return

        ordenados = self._ordenar_paises()
        print("\n--- Lista de Países ---")
        for pais in ordenados:
            print(pais)

    def consultar_indicadores(self):
        if len(self._lista_paises) == 0:
            print("Ainda não há dados carregados. Escolha primeiro a opção 1.")
            return

        pais = self._procurar_pais(input("País (nome ou código): "))
        if pais is None:
            print("País não encontrado.")
            return

        ano = self._ler_int("Ano: ")

        ev = pais.obter_valor_ano(pais.get_esperanca_vida(), ano)
        desp = pais.obter_valor_ano(pais.get_despesa(), ano)
        med = pais.obter_valor_ano(pais.get_medicos(), ano)

        print(f"\n--- Indicadores de {pais.get_nome()} ({ano}) ---")
        print("Esperança de vida:", ev if ev is not None else "Sem dados")
        print("Despesa:", desp if desp is not None else "Sem dados")
        print("Médicos:", med if med is not None else "Sem dados")

    def comparar_paises(self):
        if len(self._lista_paises) == 0:
            print("Ainda não há dados carregados. Escolha primeiro a opção 1.")
            return

        pais1 = self._procurar_pais(input("Primeiro país (nome ou código): "))
        if pais1 is None:
            print("Primeiro país não encontrado.")
            return

        pais2 = self._procurar_pais(input("Segundo país (nome ou código): "))
        if pais2 is None:
            print("Segundo país não encontrado.")
            return

        ano = self._ler_int("Ano a comparar: ")

        ev1 = pais1.obter_valor_ano(pais1.get_esperanca_vida(), ano)
        desp1 = pais1.obter_valor_ano(pais1.get_despesa(), ano)
        med1 = pais1.obter_valor_ano(pais1.get_medicos(), ano)

        ev2 = pais2.obter_valor_ano(pais2.get_esperanca_vida(), ano)
        desp2 = pais2.obter_valor_ano(pais2.get_despesa(), ano)
        med2 = pais2.obter_valor_ano(pais2.get_medicos(), ano)

        print(f"\n--- Comparação no ano {ano} ---")
        print(f"{pais1.get_nome()} -> Esperança de vida: {ev1 if ev1 is not None else 'Sem dados'} | "
              f"Despesa: {desp1 if desp1 is not None else 'Sem dados'} | "
              f"Médicos: {med1 if med1 is not None else 'Sem dados'}")
        print(f"{pais2.get_nome()} -> Esperança de vida: {ev2 if ev2 is not None else 'Sem dados'} | "
              f"Despesa: {desp2 if desp2 is not None else 'Sem dados'} | "
              f"Médicos: {med2 if med2 is not None else 'Sem dados'}")

    def criar_meta(self):
        nome = input("Nome ou código da meta: ").strip()
        if nome == "":
            print("O nome da meta não pode estar vazio.")
            return

        if self._procurar_meta(nome) is not None:
            print("Já existe uma meta com esse nome/código.")
            return

        indicador = self._escolher_indicador()
        relacao = self._escolher_relacao()
        valor = self._ler_float("Valor objetivo: ")

        nova_meta = Meta(nome, indicador, valor, relacao)
        self._lista_metas.append(nova_meta)
        print("Meta criada com sucesso!")

    def listar_metas(self):
        if len(self._lista_metas) == 0:
            print("Não existem metas criadas.")
            return

        print("\n--- Lista de Metas ---")
        posicao = 1
        for meta in self._lista_metas:
            print(f"{posicao}. {meta}")
            posicao = posicao + 1

    def editar_meta(self):
        if len(self._lista_metas) == 0:
            print("Não existem metas para editar.")
            return

        nome = input("Nome/código da meta a editar: ")
        meta = self._procurar_meta(nome)
        if meta is None:
            print("Meta não encontrada.")
            return

        print("Meta atual:", meta)
        novo_nome = input("Novo nome/código (Enter para manter): ").strip()
        if novo_nome != "":
            meta.set_nome(novo_nome)

        alterar_ind = input("Alterar indicador? (s/n): ").strip().lower()
        if alterar_ind == "s":
            meta.set_indicador(self._escolher_indicador())

        alterar_rel = input("Alterar relação? (s/n): ").strip().lower()
        if alterar_rel == "s":
            meta.set_relacao(self._escolher_relacao())

        alterar_val = input("Alterar valor objetivo? (s/n): ").strip().lower()
        if alterar_val == "s":
            meta.set_valor_objetivo(self._ler_float("Novo valor objetivo: "))

        print("Meta atualizada:", meta)

    def apagar_meta(self):
        if len(self._lista_metas) == 0:
            print("Não existem metas para apagar.")
            return

        nome = input("Nome/código da meta a apagar: ")
        meta = self._procurar_meta(nome)
        if meta is None:
            print("Meta não encontrada.")
            return

        self._lista_metas.remove(meta)
        print("Meta removida com sucesso.")
        self.listar_metas()

    def visualizar_paises_cumprem_meta(self):
        if len(self._lista_paises) == 0:
            print("Ainda não há dados carregados. Escolha primeiro a opção 1.")
            return

        if len(self._lista_metas) == 0:
            print("Não existem metas criadas. Crie uma meta primeiro.")
            return

        self.listar_metas()
        indice = self._ler_int("Escolha o número da meta: ") - 1
        if indice < 0 or indice >= len(self._lista_metas):
            print("Número de meta inválido.")
            return

        meta = self._lista_metas[indice]

        print("\nComo pretende pesquisar?")
        print("1 - Países que cumprem a meta num determinado ano")
        print("2 - Anos em que um determinado país cumpre a meta")
        modo = self._ler_int("Opção: ")

        if modo == 1:
            ano = self._ler_int("Indique o ano: ")
            encontrou = False
            print(f"\nPaíses que cumprem '{meta.get_nome()}' em {ano}:")
            for pais in self._ordenar_paises():
                valor = self._valor_indicador_ano(pais, meta.get_indicador(), ano)
                if meta.cumpre(valor):
                    print(f"- {pais.get_nome()}: {valor}")
                    encontrou = True
            if not encontrou:
                print("Nenhum país cumpre a meta neste ano.")

        elif modo == 2:
            pais = self._procurar_pais(input("Indique o país (nome ou código): "))
            if pais is None:
                print("País não encontrado.")
                return

            if meta.get_indicador() == "Esperança de vida":
                matriz = pais.get_esperanca_vida()
            elif meta.get_indicador() == "Despesa":
                matriz = pais.get_despesa()
            else:
                matriz = pais.get_medicos()

            encontrou = False
            print(f"\nAnos em que {pais.get_nome()} cumpre '{meta.get_nome()}':")
            for linha in matriz:
                ano = linha[0]
                valor = linha[1]
                if meta.cumpre(valor):
                    print(f"- Ano {ano}: {valor}")
                    encontrou = True
            if not encontrou:
                print("Este país não cumpre a meta em nenhum ano registado.")
        else:
            print("Opção inválida.")