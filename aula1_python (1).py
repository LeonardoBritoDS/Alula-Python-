# ============================================================
# PROBLEMA 1 — Classificação da média nas fronteiras
# ============================================================

# PREVISÃO E DECOMPOSIÇÃO
# Entrada(s): três notas (float)
# Processamento: calcular a média e comparar com as faixas definidas
# Saída: média com duas casas decimais e a classificação correspondente

# IMPLEMENTAÇÃO
n1 = float(input())
n2 = float(input())
n3 = float(input())

media = (n1 + n2 + n3) / 3

if media < 4:
    classificacao = "Reprovado"
elif media < 6:
    classificacao = "Recuperação"
elif media < 9:
    classificacao = "Aprovado"
else:
    classificacao = "Aprovado com destaque"

print(f"{media:.2f}")
print(classificacao)

# MICRODEFESA: por que a ordem dos testes pode alterar o resultado?
# Cada elif só é avaliado se o anterior for falso, então a primeira
# condição verdadeira decide a classificação; invertendo a ordem, uma
# faixa mais ampla poderia capturar valores que pertencem a outra faixa.


# ============================================================
# PROBLEMA 2 — Ano bissexto: o caso 1900
# ============================================================

# PREVISÃO E DECOMPOSIÇÃO
# Entrada(s): ano (int)
# Processamento: aplicar as regras de divisibilidade por 400, 100 e 4, nessa ordem
# Saída: "Bissexto" ou "Não bissexto"

# IMPLEMENTAÇÃO
ano = int(input())

if ano % 400 == 0:
    resultado = "Bissexto"
elif ano % 100 == 0:
    resultado = "Não bissexto"
elif ano % 4 == 0:
    resultado = "Bissexto"
else:
    resultado = "Não bissexto"

print(resultado)

# MICRODEFESA: por que testar somente ano % 4 == 0 é insuficiente?
# 1900 é divisível por 4, mas também por 100 e não por 400, então não é
# bissexto; testar só por 4 classificaria 1900 incorretamente como bissexto.


# ============================================================
# PROBLEMA 3 — Maior e menor com empates parciais
# ============================================================

# PREVISÃO E DECOMPOSIÇÃO
# Entrada(s): três inteiros a, b, c
# Processamento: verificar se todos são iguais; caso contrário, encontrar
# maior e menor comparando um a um, sem usar min/max
# Saída: "Todos iguais" ou o maior e o menor valor

# IMPLEMENTAÇÃO
a = int(input())
b = int(input())
c = int(input())

if a == b == c:
    print("Todos iguais")
else:
    maior = a
    if b > maior:
        maior = b
    if c > maior:
        maior = c

    menor = a
    if b < menor:
        menor = b
    if c < menor:
        menor = c

    print(maior)
    print(menor)

# MICRODEFESA: por que a > b and a > c não é suficiente para todos os casos?
# Essa condição só identifica corretamente quando a é o único maior; se
# houver empate no maior ou no menor valor, a comparação sequencial com
# atualização de uma variável cobre o caso, mas a comparação direta a>b and a>c não.


# ============================================================
# PROBLEMA 4 — Intervalo e paridade
# ============================================================

# PREVISÃO E DECOMPOSIÇÃO
# Entrada(s): um número inteiro
# Processamento: verificar se está entre 10 e 50, se é par e se as duas
# condições ocorrem ao mesmo tempo
# Saída: três valores booleanos

# IMPLEMENTAÇÃO
numero = int(input())

esta_no_intervalo = 10 <= numero <= 50
eh_par = numero % 2 == 0
atende_as_duas = esta_no_intervalo and eh_par

print(f"Está no intervalo: {esta_no_intervalo}")
print(f"É par: {eh_par}")
print(f"Atende às duas regras: {atende_as_duas}")

# MICRODEFESA: qual seria o erro lógico se a terceira regra usasse or?
# Com or, bastaria uma das condições ser verdadeira para o resultado ser
# True, então um número par fora do intervalo (ou ímpar dentro dele)
# seria indevidamente marcado como atendendo às duas regras.


# ============================================================
# PROBLEMA 5 — Contagem regressiva seletiva
# ============================================================

# PREVISÃO E DECOMPOSIÇÃO
# Entrada(s): n (int >= 0)
# Processamento: percorrer de n até 0 usando while, verificando
# divisibilidade por 5 para os valores maiores que 0
# Saída: os números, com aviso especial para múltiplos de 5

# IMPLEMENTAÇÃO
n = int(input())

i = n
while i >= 0:
    if i > 0 and i % 5 == 0:
        print(f"{i} é divisível por 5")
    else:
        print(i)
    i -= 1

# MICRODEFESA: qual linha garante que o while possa terminar?
# A linha i -= 1 diminui i a cada repetição, aproximando-o de 0,
# até que a condição i >= 0 deixe de ser satisfeita.


# ============================================================
# PROBLEMA 6 — Soma de múltiplos sem divisor zero
# ============================================================

# PREVISÃO E DECOMPOSIÇÃO
# Entrada(s): limite (int >= 1), divisor (int != 0)
# Processamento: percorrer de 1 até limite somando os valores divisíveis por divisor
# Saída: a soma acumulada

# IMPLEMENTAÇÃO
limite = int(input())
divisor = int(input())

soma = 0
for i in range(1, limite + 1):
    if i % divisor == 0:
        soma += i

print(soma)

# MICRODEFESA: por que o acumulador deve possuir um valor inicial antes do for?
# Sem um valor inicial, soma += i tentaria usar uma variável ainda não
# definida na primeira iteração, causando erro.


# ============================================================
# PROBLEMA 7 — Fatorial e os casos 0! e 1!
# ============================================================

# PREVISÃO E DECOMPOSIÇÃO
# Entrada(s): n (int >= 0)
# Processamento: multiplicar sucessivamente de 1 até n
# Saída: n!

# IMPLEMENTAÇÃO
n = int(input())

fatorial = 1
i = 1
while i <= n:
    fatorial *= i
    i += 1

print(fatorial)

# MICRODEFESA: por que iniciar o acumulador em 0 destruiria o cálculo?
# Qualquer multiplicação por 0 resulta em 0, então o produto final
# seria sempre 0, independentemente dos valores multiplicados depois.


# ============================================================
# PROBLEMA 8 — Sequência definida por passo
# ============================================================

# PREVISÃO E DECOMPOSIÇÃO
# Entrada(s): inicio, passo, quantidade (int, quantidade >= 1)
# Processamento: gerar quantidade valores somando passo repetidamente,
# sem armazenar a sequência em uma coleção
# Saída: os valores separados por vírgula

# IMPLEMENTAÇÃO
inicio = int(input())
passo = int(input())
quantidade = int(input())

valor = inicio
for i in range(quantidade):
    if i == 0:
        print(valor, end="")
    else:
        print(",", valor, end="")
    valor += passo

print()

# MICRODEFESA: por que quantidade não pode ser usada como limite numérico da sequência?
# quantidade define quantas vezes o laço repete, não um valor que a
# sequência deve alcançar; o valor final depende de inicio e passo, não de quantidade.


# ============================================================
# PROBLEMA 9 — Número primo sem interrupção antecipada
# ============================================================

# PREVISÃO E DECOMPOSIÇÃO
# Entrada(s): n (int > 1)
# Processamento: contar todos os divisores positivos de n, sem break
# Saída: se n é primo, com base na contagem de divisores

# IMPLEMENTAÇÃO
n = int(input())

divisores = 0
i = 1
while i <= n:
    if n % i == 0:
        divisores += 1
    i += 1

if divisores == 2:
    print("Primo")
else:
    print("Não primo")

# MICRODEFESA: quais são os dois divisores de um número primo?
# 1 e o próprio número; ambos precisam ser contados, pois a regra de
# "exatamente dois divisores" depende de incluir os dois extremos.


# ============================================================
# PROBLEMA 10 — Função de classificação numérica
# ============================================================

# PREVISÃO E DECOMPOSIÇÃO
# Entrada(s): um número inteiro
# Processamento: função que decide sinal e paridade, tratando zero à parte
# Saída: string com a classificação retornada pela função

# IMPLEMENTAÇÃO
def classificar_numero(numero):
    if numero == 0:
        return "zero"
    elif numero > 0:
        if numero % 2 == 0:
            return "positivo e par"
        else:
            return "positivo e ímpar"
    else:
        if numero % 2 == 0:
            return "negativo e par"
        else:
            return "negativo e ímpar"


numero = int(input())
resultado = classificar_numero(numero)
print(resultado)

# MICRODEFESA: por que zero merece uma decisão própria?
# Zero não é positivo nem negativo, então testá-lo antes evita que caia
# incorretamente em um dos outros ramos da classificação.


# ============================================================
# PROBLEMA 11 — Calculadora e retorno None
# ============================================================

# PREVISÃO E DECOMPOSIÇÃO
# Entrada(s): a, b (números) e operacao (str)
# Processamento: aplicar a operação válida ou retornar None em caso de
# operação desconhecida ou divisão por zero
# Saída: o resultado da operação ou "Operação inválida"

# IMPLEMENTAÇÃO
def calcular(a, b, operacao):
    if operacao == "+":
        return a + b
    elif operacao == "-":
        return a - b
    elif operacao == "*":
        return a * b
    elif operacao == "/":
        if b == 0:
            return None
        return a / b
    else:
        return None


a = int(input())
b = int(input())
operacao = input()

resultado = calcular(a, b, operacao)

if resultado is None:
    print("Operação inválida")
else:
    print(resultado)

# MICRODEFESA: qual a diferença entre imprimir dentro da função e retornar?
# print apenas exibe o valor naquele momento e não o disponibiliza fora
# da função; return entrega o valor para quem chamou, permitindo usá-lo
# depois, como na comparação com None.


# ============================================================
# PROBLEMA 12 — Potência por multiplicações sucessivas
# ============================================================

# PREVISÃO E DECOMPOSIÇÃO
# Entrada(s): base e expoente (expoente int >= 0)
# Processamento: multiplicar base por si mesma expoente vezes
# Saída: o resultado da potência

# IMPLEMENTAÇÃO
def potencia(base, expoente):
    resultado = 1
    i = 0
    while i < expoente:
        resultado *= base
        i += 1
    return resultado


base = int(input())
expoente = int(input())
print(potencia(base, expoente))

# MICRODEFESA: por que o resultado inicial precisa ser 1?
# 1 é o elemento neutro da multiplicação, então as multiplicações
# sucessivas constroem o valor correto; quando expoente é 0, o laço
# nunca executa e resultado permanece 1, que é a resposta certa.


# ============================================================
# PROBLEMA 13 — Soma dos dígitos sem str
# ============================================================

# PREVISÃO E DECOMPOSIÇÃO
# Entrada(s): um inteiro positivo
# Processamento: extrair cada dígito com % 10 e remover com // 10, somando
# Saída: a soma dos dígitos

# IMPLEMENTAÇÃO
numero = int(input())

soma = 0
temp = numero
while temp > 0:
    soma += temp % 10
    temp //= 10

print(soma)

# MICRODEFESA: o que % 10 extrai e o que // 10 remove?
# % 10 extrai o último dígito do número; // 10 descarta esse mesmo
# dígito, deslocando os demais para a posição seguinte.


# ============================================================
# PROBLEMA 14 — Inversão numérica e zeros à direita
# ============================================================

# PREVISÃO E DECOMPOSIÇÃO
# Entrada(s): um inteiro positivo
# Processamento: extrair dígitos com % 10 e // 10, reconstruindo o
# número invertido multiplicando por 10 a cada passo
# Saída: o número com os dígitos invertidos

# IMPLEMENTAÇÃO
numero = int(input())

invertido = 0
temp = numero
while temp > 0:
    digito = temp % 10
    invertido = invertido * 10 + digito
    temp //= 10

print(invertido)

# MICRODEFESA: por que 1200 invertido numericamente resulta em 21?
# Os zeros que ficariam à esquerda do valor invertido não têm valor
# posicional em um inteiro, então são simplesmente descartados.


# ============================================================
# PROBLEMA 15 — Palíndromo preservando o valor original
# ============================================================

# PREVISÃO E DECOMPOSIÇÃO
# Entrada(s): um inteiro positivo
# Processamento: guardar o valor original, inverter os dígitos usando
# uma variável separada e comparar os dois valores
# Saída: True ou False, e a mensagem correspondente

# IMPLEMENTAÇÃO
def eh_palindromo(numero):
    original = numero
    invertido = 0
    temp = numero
    while temp > 0:
        digito = temp % 10
        invertido = invertido * 10 + digito
        temp //= 10
    return invertido == original


numero = int(input())
if eh_palindromo(numero):
    print("Palíndromo")
else:
    print("Não palíndromo")

# MICRODEFESA: qual valor precisa ser preservado e por quê?
# O valor original precisa ser preservado em uma variável separada
# (original), pois a inversão consome os dígitos de temp; se numero
# fosse alterado diretamente, não haveria com o que comparar no final.
