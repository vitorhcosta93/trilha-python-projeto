# #### Inteiros (`int`)

# 1. Escreva um programa que soma dois números inteiros inseridos pelo usuário.

# numero1 = int(input("Digite um número: "))
# numero2 = int(input("Digite outro número: "))

# print(numero1 + numero2)

# 2. Crie um programa que receba um número do usuário e calcule o resto da divisão desse número por 5.

# numero1 = int(input("Digite um número: "))

# print(numero1 % 5)

# 3. Desenvolva um programa que multiplique dois números fornecidos pelo usuário e mostre o resultado.

# numero1 = int(input("Digite um número: "))
# numero2 = int(input("Digite outro número: "))

# print(numero1 * numero2)

# 4. Faça um programa que peça dois números inteiros e imprima a divisão inteira do primeiro pelo segundo.
# 5. Escreva um programa que calcule o quadrado de um número fornecido pelo usuário.

# #### Números de Ponto Flutuante (`float`)

# 6. Escreva um programa que receba dois números flutuantes e realize sua adição.
# 7. Crie um programa que calcule a média de dois números flutuantes fornecidos pelo usuário.
# numero1 = float(input("Digite um número: "))
# numero2 = float(input("Digite outro número: "))

# print((numero1 + numero2)/2)
# 8. Desenvolva um programa que calcule a potência de um número (base e expoente fornecidos pelo usuário).
# 9. Faça um programa que converta a temperatura de Celsius para Fahrenheit.
# temp_celsius = float(input("Forneça a temperatura em celsius: "))

# temp_fahrenheit = (temp_celsius * (9/5)) + 32

# print(f"A temperatura em Fahrenhein é: {temp_fahrenheit} ºF")


# 10. Escreva um programa que calcule a área de um círculo, recebendo o raio como entrada.



# #### Strings (`str`)

# 11. Escreva um programa que receba uma string do usuário e a converta para maiúsculas.
# palavra = str(input("Digite uma palavra: "))

# print(palavra.upper())
# 12. Crie um programa que receba o nome completo do usuário e imprima o nome com todas as letras minúsculas.
# 13. Desenvolva um programa que peça ao usuário para inserir uma frase e, em seguida, imprima esta frase sem espaços em branco no início e no final.
# frase = str(input("Digite uma frase: "))

# print(frase.strip())
# 14. Faça um programa que peça ao usuário para digitar uma data no formato "dd/mm/aaaa" e, em seguida, imprima o dia, o mês e o ano separadamente.
# data = input("Digite uma data válida: ")
# dia, mes, ano = data.split("/")

# print(f"O dia é {dia}, o mês é {mes}, o ano é {ano}")
# 15. Escreva um programa que concatene duas strings fornecidas pelo usuário.

# #### Booleanos (`bool`)

# 16. Escreva um programa que avalie duas expressões booleanas inseridas pelo usuário e retorne o resultado da operação AND entre elas.
# 17. Crie um programa que receba dois valores booleanos do usuário e retorne o resultado da operação OR.
# 18. Desenvolva um programa que peça ao usuário para inserir um valor booleano e, em seguida, inverta esse valor.
# valor_booleano = bool(input("Insira um valor booleano (True/False): "))

# valor_bool_final = not valor_booleano

# print(f"O inverso de {valor_booleano} é {valor_bool_final}")
# 19. Faça um programa que compare se dois números fornecidos pelo usuário são iguais.
# 20. Escreva um programa que verifique se dois números fornecidos pelo usuário são diferentes.

# #### try-except e if

# 21: Conversor de Temperatura
# try:
#     celsius = float(input("Digite a temperatura em Celsius: "))
#     fahrenheit = (celsius * 9/5) + 32
#     print(f"{celsius}°C é igual a {fahrenheit}°F.")
# except ValueError:
#     print("Por favor, digite um número válido para a temperatura.")
# # 22: Verificador de Palíndromo
# try:
#     palavra = input("Digite uma palavra: ")
#     if isinstance(palavra, str):
#         palavra = palavra.replace(" ","").lower()
#         if palavra == palavra[::-1]:
#             print("É um palíndromo")
#         else:
#             print("Não é um palíndromo")
#     else:
#         print("Digite uma palavra válida")
# except ValueError:
#     print("Por favor, digite uma palavra ou frase")
# 23: Calculadora Simples
# 24: Classificador de Números
# 25: Conversão de Tipo com Validação
entrada_lista = input("Digite os números separado por vírgula: ")
numeros_str = entrada_lista.split(",")
lista = []

try:
    for i in numeros_str:
        lista.append(int(i.strip()))
    print("Lista de números: ", lista)
except:
    print("Digite valores válidos")