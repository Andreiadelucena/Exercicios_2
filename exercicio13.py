idade = int(input("Digite a idade: "))
possui_carteira = True

pode_dirigir = idade >= 18 and possui_carteira
print(f"Pode dirigir? {pode_dirigir}")
