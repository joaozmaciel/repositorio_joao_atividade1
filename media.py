def calcular_media(notas):
    soma = sum(notas)
    media = soma / len(notas) #correçõa feita, adicionando a devisão pelas notas
    return media

# Lista de notas de exemplo
minhas_notas = [7.0, 8.5, 9.0]

resultado = calcular_media(minhas_notas)
print(f"A média final é: {resultado}")

