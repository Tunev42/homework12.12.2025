import random
import time
def fun():
    tic = time.perf_counter()
    n = 5
    k = 11
    len = 11
    number = [random.randint(1, k)for i in range(len)]
    print(number)
    number.sort()
    print(number)
    for l in range(1):
        couner = number[5]
        print(couner)
    while True:
        if n > couner:
            for k in range(1):
                couner2 = number[8]
            if n > couner2:
                for j in range(1):
                    couner3 = number[9]
                if n == couner3:
                    number.insert(9, n)
                    break
                elif n > couner3:
                    number.insert(10, n)
                    break
                break
            elif n < couner2:
                for h in range(1):
                    couner4 = number[7]
                if n == couner4:
                    number.insert(7, n)
                    break
                elif n < couner4:
                    number.insert(6, n)
                    break
                break
            break
        elif n < couner:
            for j in range(1):
                couners = number[2]
            if n > couners:
                number.insert(4, n)
                break
            elif n < couners:
                for _ in range(1):
                    couner1 = number[2]
                if n == couner1:
                    number.insert(2, n)
                    break
                elif n < couner1:
                    number.insert(1, n)
                    break
                else:
                    continue
                break
            break
        elif n == couner:
            number.insert(5, n)
            break
    print(number)
    toc = time.perf_counter()
    print(f"Вычисление заняло {toc - tic:0.4f}секунд")
fun()