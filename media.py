def calcular_media(notas):
    # Bug proposital: soma as notas, mas não divide pela quantidade de notas
    soma = sum(notas)
    media = soma 
    return media

# Lista de notas de exemplo
minhas_notas = [7.0, 8.5, 9.0]

resultado = calcular_media(minhas_notas)
print(f"A média final é: {resultado}")