import math
#1 aastajad tase 1
def season(kuu):
    if kuu in (12,1,2):
        return "talv"
    elif kuu in (3,4,5):
        return "kevad"
    elif kuu in (6,7,8):
        return "suvi"
    elif kuu in (9,10,11):
        return "sügis"
    else:
        print("Vigane kuu")

#2 ruut tase 1
def ruut(a):                      
    umbermoot = 4 * a
    pindala = a * a
    diagonaali = round(a * math.sqrt(2), 2)
    return umbermoot, pindala, diagonaali

#3 arithmetic tase 1
def arithmetic(a, b, märk):
    if märk == "-":
        return a - b
    elif märk == "+":
        return a + b
    elif märk == "*":
        return a * b
    elif märk == "/":
        return a / b
    else:
        print("Viga")

#4 pangahoius tase 2
def pank(a:float, aastad:int)-> float:
    for i in range(aastad):
        a *= 1.10
    return a

#5 fibonacci tase 3
def fibonacci(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i - 1] + fib[i - 2])
        return fib

