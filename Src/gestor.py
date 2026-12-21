from gestorDados import GestorDados
from meta import Meta


def obter_nome_minusculas(pais):
    return pais.get_nome().lower()


class Gestor:
    def __init__(self, pasta_data="data"):
        self.lista_paises = []
        self.lista_metas = []
        self.gestor_dados = GestorDados(pasta_data)

    def carregar_datasets(self):
        mapa_paises = {}

        ok1, res1 = self.gestor_dados.carregar_esperanca_vida(mapa_paises)
        if not ok1:
            return False, res1

        ok2, res2 = self.gestor_dados.carregar_despesa_saude(mapa_paises)
        if not ok2:
            return False, res2

        ok3, res3 = self.gestor_dados.carregar_medicos(mapa_paises)
        if not ok3:
            return False, res3

        self.lista_paises = list(mapa_paises.values())
        self.lista_paises.sort(key=obter_nome_minusculas)
        return (
            True,
            f"Datasets carregados ({len(self.lista_paises)} paises; linhas: {res1}, {res2}, {res3}).",
        )

    def listar_paises(self):
        lista = list(self.lista_paises)
        lista.sort(key=obter_nome_minusculas)
        return lista

    def procurar_pais(self, termo):
        alvo = termo.strip().lower()
        for pais in self.lista_paises:
            if pais.get_nome().lower() == alvo or pais.get_codigo().lower() == alvo:
                return pais
        return None

    def consultar_indicadores(self, termo_pais, ano):
        pais = self.procurar_pais(termo_pais)
        if pais is None:
            return None
        return {
            "pais": pais,
            "ano": ano,
            "esperanca_vida": pais.obter_valor("esperanca_vida", ano),
            "despesa": pais.obter_valor("despesa", ano),
            "medicos": pais.obter_valor("medicos", ano),
        }

    def comparar_paises(self, pais_1, pais_2, ano):
        return self.consultar_indicadores(pais_1, ano), self.consultar_indicadores(pais_2, ano)

    def criar_meta(self, nome, indicador, valor_objetivo, relacao):
        meta = Meta(nome, indicador, valor_objetivo, relacao)
        self.lista_metas.append(meta)
        return meta

    def listar_metas(self):
        return list(self.lista_metas)

    def editar_meta(self, indice, nome, indicador, valor_objetivo, relacao):
        if indice < 0 or indice >= len(self.lista_metas):
            return False
        meta = self.lista_metas[indice]
        meta.set_nome(nome)
        meta.set_indicador(indicador)
        meta.set_valor_objetivo(valor_objetivo)
        meta.set_relacao(relacao)
        return True

    def apagar_meta(self, indice):
        if indice < 0 or indice >= len(self.lista_metas):
            return False
        self.lista_metas.pop(indice)
        return True

    def visualizar_paises_cumprem_meta(self, indice, ano=None):
        if indice < 0 or indice >= len(self.lista_metas):
            return []

        meta = self.lista_metas[indice]
        indicador = meta.get_indicador()
        resultados = []

        for pais in self.listar_paises():
            if indicador == "esperanca_vida":
                dados = pais.esperanca_vida
            elif indicador == "despesa":
                dados = pais.despesa
            elif indicador == "medicos":
                dados = pais.medicos
            else:
                dados = {}

            if ano is not None:
                if ano in dados and meta.avaliar(dados[ano]):
                    resultados.append((pais, ano, dados[ano]))
            else:
                anos = sorted(dados.keys())
                for a in anos:
                    if meta.avaliar(dados[a]):
                        resultados.append((pais, a, dados[a]))

        return resultados