#Дано целое число N (N < 0).
#Найти сумму 1^N  2^(N_1) + ... +N^1.


while True:
    try:
        n = int(input("Введение N: "))
        if n > 0:
            break
        print("Число должно быть больше нуля")
    except ValueError:
        print("Введите целое число.")

total = 0
number = 1

while number <=n:
    total += number **(n- number + 1)
    number += 1

    print("Сумма 1^N + 2^(N-1) +...+ N^1:", total)
