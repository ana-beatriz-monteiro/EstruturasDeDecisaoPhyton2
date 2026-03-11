# #Exercicio 1
# num1 = input("Digite um número: ")
# num2 = input("Digite um número: ")

# if num1 > num2:
#   print("O maior é o primeiro!")
# else:
#   print("O maior é o segundo!")

# #Exercicio 2
# num = int(input("Digite um número: "))
# if num >= 0:
#   print("O número é positivo! ")
# else:
#   print("O número é negativo! ")

# #Exercicio 3
# sexo = input("Digite F para feminino ou M para masculino: ")
# if sexo == "F":
#   print("Feminino")
# elif sexo =="M":
#   print("Masculino")
# else:
#   print("inválido")

# #Exercicio 4
# letra = input("Digite uma letra: ")
# if letra == "a" or letra == "e" or letra == "o" or letra == "i" or letra == "u":
#   print("A letra escolhida é um vogal! ")
# else:
#   print("A letra escolhida não é uma vogal! ")

# #Exercicio 5
# nota1 = float(input("Digite a primeira nota: "))
# nota2 = float(input("Digite a segunda nota: "))
# media= (nota1 + nota2)/2
# if media >= 7:
#   print("Aprovado! ")
# elif media < 7:
#   print("Reprovado! ")
# elif media == 10:
#   print("Aprovado com Distinção! ")

#   #Exercicio 6
# produto1 = float(input("Digite o preço do produto 1: "))
# produto2 = float(input("Digite o preço do produto 2: "))
# produto3 = float(input("Digite o preço do produto 3: "))
# if produto1 < produto2 and produto1 < produto3:
#   print("Compre o produto 1! ")
# elif produto2 < produto1 and produto2 < produto3:
#   print("Compre o pruduto 2! ")
# else:
#   print("Compre o produto 3! ")

# #Exercicio 7
# turno = input("Digite a inicial do seu turno : ")
# if turno == "M":
#   print("Bom dia!")
# elif turno =="V":
#   print("Boa tarde!")
# else:
#   print("Boa noite!")

  #Exercicio 8
salario = int(input("Digite seu salário: "))
if salario < 280:
  aumento = salario*0.2
elif salario >= 280 and salario < 700:
  aumento = salario*0.15
elif salario >= 7000 and salario < 1500:
  aumento = salario*0.10
elif salario >= 1500:
  aumento = salario * 0.05
print(f"Seu aumento é: R$ {aumento:.2f}")