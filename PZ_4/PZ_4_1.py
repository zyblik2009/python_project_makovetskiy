# Дано вещественное число X и целое число N (N > 0).
# Найти значение выражения X - X^3/3! + X^5/5! - ...
# + (-1)^N * X^(2*N+1)/(2*N+1)!.
# Здесь N! = 1 * 2 * ... * N. Полученное число является
# приближённым значением функции sin в точке X.


while True:
    try:
        x = float(input("Введите X в радианах: "))
        if -float("inf") < x < float("inf"):
            break
    except ValueError:
        pass
    print("Введите конечное вещественное число.")

while True:
    try:
        n = int(input("Введите N: "))
        if n > 0:
            break
        print("Число должно быть больше нуля.")
    except ValueError:
        print("Введите целое число.")

term = x
total = term
k = 1

while k <= n:
    term *= -(x * x) / ((2 * k) * (2 * k + 1))
    total += term
    k += 1

print("Приближённое значение sin(X):", total)