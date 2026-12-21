import csv
from pais import Pais


class GestorDados:
    def __init__(self, pasta_data="data"):
        self.pasta_data = pasta_data

    def ler_ficheiro(self, nome_ficheiro, indicador, paises):
        caminho = self.pasta_data + "/" + nome_ficheiro
        total = 0

        try:
            with open(caminho, "r", encoding="utf-8") as ficheiro:
                leitor = csv.reader(ficheiro)
                next(leitor, None)

                for linha in leitor: 
                    if len(linha) < 4:
                        continue

                    nome = linha[0].strip()
                    codigo = linha[1].strip()
                    ano_txt = linha[2].strip()
                    valor_txt = linha[3].strip()

                    if nome == "" or ano_txt == "" or valor_txt == "":
                        continue

                    try:
                        ano = int(float(ano_txt))
                        valor = float(valor_txt)
                    except ValueError:
                        continue

                    resposta = nome.lower()
                    if resposta not in paises:
                        paises[resposta] = Pais(nome, codigo)
                    elif codigo != "" and paises[resposta].get_codigo() == "":
                        paises[resposta].set_codigo(codigo)

                    paises[resposta].adicionar_valor(indicador, ano, valor)
                    total = total + 1

            return True, total
        except FileNotFoundError:
            return False, f"Ficheiro nao encontrado: {caminho}"
        except OSError:
            return False, f"Erro ao ler o ficheiro: {caminho}"

    def carregar_esperanca_vida(self, paises):
        return self.ler_ficheiro("esperanca_vida.csv", "esperanca_vida", paises)

    def carregar_despesa_saude(self, paises):
        return self.ler_ficheiro("despesa_saude.csv", "despesa", paises)

    def carregar_medicos(self, paises):
        return self.ler_ficheiro("medicos.csv", "medicos", paises)