import random
import time
# def binary_search(data, elem):
#     low = 0
#     high = len(data) - 1
#     while low <= high:
#         middle = (low + high) // 2
#         if data[middle] == elem:
#             return middle
#         elif data[middle] > elem:
#             high = middle - 1
#         else:
#             low = middle + 1
#             return -1
# binary_search()
def fun():
    tic = time.perf_counter()
    n = 10
    k = 30
    len = 11
    number = [random.randint(0, k)for i in range(len)]
    print(number)
    for l in range(1):
        couner = number[5]
        print(couner)
    if n > couner:
        number.remove(number[0] and number[1] and number[2] and  number[3] and number[4] and number[5])
    elif n < couner:
        for j in range(1):
            couners = number[3]
        if n > couners:
            for i in range(1):
                couner1 = number[2]
            if n == couner1:
                number.append(number[2])
    print(number)
    toc = time.perf_counter()
    print(f"Вычисление заняло {toc - tic:0.4f}секунд")
fun()