import random
import time
def fun():
    tic = time.perf_counter()
    print("Введите максимальное число")
    max =  int(input())
    print("Введите сколько чисел вы хотите")
    lens = int(input())
    number = [random.randint(0, max)for _ in range(lens)]
    print("Введите своё число")
    n = int(input())
    number.append(n)
    number.sort()
    print(number)
    toc = time.perf_counter()
    print(f"Вычисление заняло {toc - tic:0.4f}секунд")
fun()