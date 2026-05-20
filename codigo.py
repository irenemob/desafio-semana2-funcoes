

def calcular_area(largura, altura):
    return largura * altura
largura_user = float(input("Qual a largura do retângulo, em metros?"))
altura_user = float(input("E qual a sua altura, em metros?"))

area_user = calcular_area(largura_user, altura_user)
print("\n ANALISANDO.....")
print(f"\nA Área do retângulo inserido é de {area_user:.2f} metros quadrados")

def calcular_diagonal(largura, altura):
    return (largura**2 + altura**2) ** 0.5 
diagonal_user = calcular_diagonal(largura_user, altura_user)
print(f"E a sua diagonal mede {diagonal_user:.2f} metros")

calcular_area_lambda = lambda largura, altura: largura * altura 
area_lambda = calcular_area_lambda(largura_user, altura_user)
print(f"A área calculada com a função do tipo lambda também é de {area_lambda:.2f} metros quadrados!")