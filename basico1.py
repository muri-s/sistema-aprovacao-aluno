def verificar_aprovacao():
    nome = input("Digite o seu nome: ")
    idade = int(input("Digite a sua idade: "))
    nota =float(input("Digite a sua nota: "))

    if nota >= 6:
        print('Aprovado')
    else:
        print('Reprovado')

verificar_aprovacao()