# Leia um inteiro e informe:
# se é par ou ímpar;
# se é positivo, negativo ou zero;
# se é múltiplo de 5.
# Ex.: -10 → “Par, Negativo, Múltiplo de 5”.
# Lê um número inteiro do usuário
numero = int(input("Digite um número inteiro: "))
if numero % 2 == 0:
    print("O número é PAR.")
else:
    print("O número é ÍMPAR.")
if numero > 0:
    print("O número é POSITIVO.")
elif numero < 0:
    print("O número é NEGATIVO.")
else:
    print("O número é ZERO.")
if numero % 5 == 0:
    print("O número é múltiplo de 5.")
else:
    print("O número NÃO é múltiplo de 5.")