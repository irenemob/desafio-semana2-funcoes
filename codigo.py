
# funcoes
def calcular_area(largura, altura):
    return largura * altura

def calcular_diagonal(largura, altura):
    return (largura**2 + altura**2) ** 0.5 

calcular_area_lambda = lambda largura, altura: largura * altura 


# titulo bonitinho
print("=" * 45)
print("      CALCULADORA DE ÁREA E DIAGONAL!!")
print("=" * 45)


# fazer o while p repetir
continuar = 'S'

while continuar == 'S':
    # entradas do user
    largura_user = float(input("\nQual a largura do retângulo, em metros? "))
    altura_user = float(input("E qual a sua altura, em metros? "))

    print("\nANALISANDO.....")
    
    # resultados
    area_user = calcular_area(largura_user, altura_user)
    print(f"\nA Área do retângulo inserido é de {area_user:.2f} metros quadrados.")


    diagonal_user = calcular_diagonal(largura_user, altura_user)
    print(f"E a sua diagonal mede {diagonal_user:.2f} metros.")


    area_lambda = calcular_area_lambda(largura_user, altura_user)
    print(f"A área calculada no modo 'lambda' também é de {area_lambda:.2f} metros quadrados!")


    continuar = str(input("\nDeseja calcular outro retângulo? (S/N) ")).upper()

print("\nCalculadora encerrada.")