print("-"*35)
print("        SEJA BEM-VINDO(A)")
print("-"*35)

soma_das_notas = 0.0
quantidade_da_nota = 4

for i in range(quantidade_da_nota):
    prompt = (f"Digite a nota do {i + 1}º Bimestre: ")
    nota = float(input(prompt))
    soma_das_notas += nota


media = soma_das_notas / quantidade_da_nota


if (media >= 7):
    print("Parabéns Aluno Aprovado!")
    print(f"Média: {media}")

elif (media >= 4 and media < 7):
    print("Aluno em Recuperação")
    print(f"Média: {media}")

else:
    print("ATENÇÃO! ALUNO REPROVADO")
    print(f"Média: {media}")
