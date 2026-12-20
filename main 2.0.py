import csv


class Pais:
    def __init__(self, nome, codigo=""):
        self.nome = nome
        self.codigo = codigo
        self.esperanca_vida = {}
        self.despesa = {}
        self.medicos = {}

    def get_nome(self):
        return self.nome

    def set_nome(self, nome):
        self.nome = nome

    def get_codigo(self):
        return self.codigo

    def set_codigo(self, codigo):
        self.codigo = codigo

    def __str__(self):
        return f"{self.nome} ({self.codigo})"


class Meta:
    def __init__(self, nome, indicador, valor_objetivo, relacao):
        self.nome = nome
        self.indicador = indicador
        self.valor_objetivo = valor_objetivo
        self.relacao = relacao

    def get_nome(self):
        return self.nome

    def set_nome(self, nome):
        self.nome = nome

    def get_indicador(self):
        return self.indicador

    def set_indicador(self, indicador):
        self.indicador = indicador

    def get_valor_objetivo(self):
        return self.valor_objetivo

    def set_valor_objetivo(self, valor_objetivo):
        self.valor_objetivo = valor_objetivo

    def get_relacao(self):
        return self.relacao

    def set_relacao(self, relacao):
        self.relacao = relacao

    def __str__(self):
        return f"{self.nome}: {self.indicador} {self.relacao} {self.valor_objetivo}"


class GestorDados:
    def carregar_esperanca_vida(self, caminho="data/esperanca_vida.csv"):
        with open(caminho, "r") as ficheiro:
            leitor_csv = csv.reader(ficheiro)
            next(leitor_csv, None)
            linhas = []
            for linha in leitor_csv:
                linhas.append(linha)
            return linhas

    def carregar_despesa_saude(self, caminho="data/despesa_saude.csv"):
        with open(caminho, "r") as ficheiro:
            leitor_csv = csv.reader(ficheiro)
            next(leitor_csv, None)
            linhas = []
            for linha in leitor_csv:
                linhas.append(linha)
            return linhas

    def carregar_medicos(self, caminho="data/medicos.csv"):
        with open(caminho, "r") as ficheiro:
            leitor_csv = csv.reader(ficheiro)
            next(leitor_csv, None)
            linhas = []
            for linha in leitor_csv:
                linhas.append(linha)
            return linhas


class Gestor:
    def __init__(self):
        self.lista_paises = []
        self.lista_metas = []
        self.gestor_dados = GestorDados()

    def carregar_datasets(self):
        dados_ev = self.gestor_dados.carregar_esperanca_vida()
        dados_ds = self.gestor_dados.carregar_despesa_saude()
        dados_md = self.gestor_dados.carregar_medicos()
        return dados_ev, dados_ds, dados_md

    def listar_paises(self):
        return self.lista_paises

    def consultar_indicadores(self, pais, ano):
        return None

    def comparar_paises(self, pais1, pais2, ano):
        return None

    def criar_meta(self, nome, indicador, valor_objetivo, relacao):
        meta = Meta(nome, indicador, valor_objetivo, relacao)
        self.lista_metas.append(meta)
        return meta

    def listar_metas(self):
        return self.lista_metas

    def editar_meta(self, indice, nome, indicador, valor_objetivo, relacao):
        meta = self.lista_metas[indice]
        meta.set_nome(nome)
        meta.set_indicador(indicador)
        meta.set_valor_objetivo(valor_objetivo)
        meta.set_relacao(relacao)

    def apagar_meta(self, indice):
        self.lista_metas.pop(indice)

    def visualizar_paises_cumprem_meta(self, indice, ano):
        return []


def mostrar_menu():
    print("=" * 54)
    print(" Plataforma de Monitorização de Indicadores de Saúde ")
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


def main():
    gestor = Gestor()

    while True:
        try:
            mostrar_menu()
            escolha = int(input("Escolha uma opção: "))

            if escolha == 1:
                try:
                    dados_ev, dados_ds, dados_md = gestor.carregar_datasets()
                    print("Datasets carregados.")
                    print(
                        "Linhas lidas:",
                        len(dados_ev),
                        len(dados_ds),
                        len(dados_md),
                    )
                except FileNotFoundError:
                    print("Erro: ficheiro não encontrado.")

            elif escolha == 2:
                print("Listar países")
                for pais in gestor.listar_paises():
                    print(pais)

            elif escolha == 3:
                print("Consultar indicadores de um país / ano")
                pais = input("País: ")
                ano = int(input("Ano: "))
                gestor.consultar_indicadores(pais, ano)

            elif escolha == 4:
                print("Comparar indicadores entre países")
                pais1 = input("País 1: ")
                pais2 = input("País 2: ")
                ano = int(input("Ano: "))
                gestor.comparar_paises(pais1, pais2, ano)

            elif escolha == 5:
                print("Criar meta de saúde")
                nome = input("Nome/Código: ")
                indicador = input("Indicador: ")
                valor_objetivo = float(input("Valor objetivo: "))
                relacao = input("Relação: ")
                gestor.criar_meta(nome, indicador, valor_objetivo, relacao)

            elif escolha == 6:
                print("Listar metas")
                for meta in gestor.listar_metas():
                    print(meta)

            elif escolha == 7:
                print("Editar meta")
                indice = int(input("Índice da meta: "))
                nome = input("Novo nome/Código: ")
                indicador = input("Novo indicador: ")
                valor_objetivo = float(input("Novo valor objetivo: "))
                relacao = input("Nova relação: ")
                gestor.editar_meta(indice, nome, indicador, valor_objetivo, relacao)

            elif escolha == 8:
                print("Apagar meta")
                indice = int(input("Índice da meta: "))
                gestor.apagar_meta(indice)
                for meta in gestor.listar_metas():
                    print(meta)

            elif escolha == 9:
                print("Visualizar países que cumprem uma meta selecionada")
                indice = int(input("Índice da meta: "))
                ano = int(input("Ano: "))
                gestor.visualizar_paises_cumprem_meta(indice, ano)

            elif escolha == 10:
                print("Sair do programa...")
                break

            else:
                print("Opção inválida. Por favor, digite um número de 1 a 10.")

        except ValueError:
            print("Opção inválida. Por favor, digite um número de 1 a 10.")


if __name__ == "__main__":
    main()