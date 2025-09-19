# nome = str (input("Digite seu nome:"))
# idade = int (input("Digite sua idade:"))
# cidade = str (input("Digite sua cidade: "))

# print(f"Bem vindo !!! {nome}")

# numero = int (input("Digite primeiro numero: "))
# numero2 = int (input("Digite segundo numero: "))

# soma = numero + numero2
# sub = numero - numero2
# mult = numero * numero2
# div = numero / numero2

# print(soma)
# print(sub)
# print(mult)
# print(div)

# print(numero + numero2)

# idade = int (input("Digite sua Idade: "))

# if idade <= 18:
#     print("menor de idade")
# else:
#     print("maior de idade")
    

# nota = int (input("Digite a nota:"))

# if nota >= 9:
#     print("excelente")

# elif nota >= 7:
#     print("Bom")

# elif nota >= 6:
#     print("Regular")

# else:
#     ("Reprovado")

while True:

    print('''Bem vindo ao menu interativo Digite a opção deseja
          1 - Calculadora 
          2 - Calculador média
          3 - Calculador de numeros
          4 - Verificador par ou impar
          0 - Encerrar programa
          
          
          ''')
    
    opcao = int (input("Digite a opção desejada: "))
    if opcao == 1:
        print("\nBem vindo a calculadora\n")
        num1 = int(input("Digite um numero: "))
        num2 = int(input("Digite outro numero: "))
        operador_mat = input("Digite a operação matemática que deseja fazer. +, -, *, /: ")
        print("")
        if operador_mat == "+":
            print(f"{num1} + {num2} = {num1+num2}")
        elif operador_mat == "*":
            print(f"{num1} * {num2} = {num1*num2}")
        elif operador_mat == "-":
            print(f"{num1} - {num2} = {num1-num2}")
        elif operador_mat == "/":
            print(f"{num1} / {num2} = {num1/num2}")
    
    elif opcao == 2:
        print("\nBem vindo CALCULADORA MÉDIA\n")
        numeros = int (input("Digite quantos numeros irá inserir para fazer a média"))
        soma = 0
        for i in range(1, numeros+1):
            n_usuario = int(input(f"Digite o {i}º numero: "))
            soma += n_usuario
        media = soma/numeros
        print(f"A média dos numeros e {media}. ")

    elif opcao == 3:
        print("\nBem vindo CONTADOR DE NUMEROS\n")
        n_pra_contar = int(input("Digite até onde irá contar: "))
        for i in range(1,n_pra_contar+1):
            print(i)

    elif opcao == 0:
        print("Programa encerrado")
        break



