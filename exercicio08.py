saldo_bancario = 1000

deposito = float(input("Digite o valor do depósito: "))
saque = float(input("Digite o valor do saque: "))
fator_juros = float(input("Digite o fator de juros: "))

saldo_bancario += deposito
saldo_bancario -= saque
saldo_bancario *= fator_juros

print(f"Saldo final: {saldo_bancario}")
