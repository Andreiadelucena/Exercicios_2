idade_usuario = int(input("Digite sua idade: "))
IDADE_MINIMA = 18

maior = idade_usuario >= IDADE_MINIMA
menor = idade_usuario < IDADE_MINIMA

print(f"O usuário é maior de idade? {maior}")
print(f"O usuário é menor de idade? {menor}")
