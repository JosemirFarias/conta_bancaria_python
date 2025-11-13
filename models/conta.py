class Conta:
    def __init__(self, numero, cliente, saldo_inicial=0):
        self.numero = numero
        self.cliente = cliente
        self.saldo = saldo_inicial

    def ver_saldo(self):
        return self.saldo
        