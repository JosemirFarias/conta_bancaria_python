def deposito(conta, valor):
    if valor <= 0:
        return "Valor inválido"
    conta.saldo += valor
    return f"Depósito de R$ {valor:.2f} realizado!"

def sacar(conta, valor):
    if valor <= 0:
        return "Valor inválido"
    elif valor > conta.saldo:
        return "Saldo insuficiente!"
    conta.saldo -= valor
    return f"Saque de R$ {valor:.2f} realizado!"