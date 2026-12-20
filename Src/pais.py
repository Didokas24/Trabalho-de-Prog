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

    def adicionar_valor(self, indicador, ano, valor):
        if indicador == "esperanca_vida":
            self.esperanca_vida[ano] = valor
        elif indicador == "despesa":
            self.despesa[ano] = valor
        elif indicador == "medicos":
            self.medicos[ano] = valor

    def obter_valor(self, indicador, ano):
        if indicador == "esperanca_vida":
            return self.esperanca_vida.get(ano)
        elif indicador == "despesa":
            return self.despesa.get(ano)
        elif indicador == "medicos":
            return self.medicos.get(ano)
        return None

    def __str__(self):
        return f"{self.nome} ({self.codigo})"