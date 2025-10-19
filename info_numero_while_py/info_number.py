numero_digitado = []
print("-"*35)
print("LISTA DE NÚMEROS ORDENADOS")
print("-"*35)

while True:
    entrada = input("Digite um número por vez: ('Sair' para finalizar)").strip().lower()

    if entrada == 'sair' or not entrada:
        break

    try:
        numero = float(entrada)
        numero_digitado.append(numero)

    except ValueError:
        print("[CARACTERE INVÁLIDO] DIGITE APENAS NÚMEROS")
        continue
    numero_digitado.sort()

print("-"*45)
print("Lista dos Números Digitados")
print(numero_digitado)
print("-"*45)