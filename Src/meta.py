class Meta:
    def __init__(self, nome, indicador, valor_objetivo, relacao):
        self.nome = nome
        self.indicador = indicador
        self.valor_objetivo = float(valor_objetivo)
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
        self.valor_objetivo = float(valor_objetivo)

    def get_relacao(self):
        return self.relacao

    def set_relacao(self, relacao):
        self.relacao = relacao

    def avaliar(self, valor):
        if valor is None:
            return False
        if self.relacao == ">":
            return valor > self.valor_objetivo
        if self.relacao == "<":
            return valor < self.valor_objetivo
        if self.relacao == "==":
            return valor == self.valor_objetivo
        if self.relacao == ">=":
            return valor >= self.valor_objetivo
        if self.relacao == "<=":
            return valor <= self.valor_objetivo
        return False

    def __str__(self):
        return f"{self.nome}: {self.indicador} {self.relacao} {self.valor_objetivo}"