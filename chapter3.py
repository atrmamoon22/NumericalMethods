import numpy as np

# es = (0.5 * 10**(2-n)) %, for n digit accuracy
def iterative():
    # find e^0.5
    true_value = 1.648721
    current_approx = 1
    prev_approx = 0
    es = 0.05 # %
    ea = 1
    n = 1
    while True:
        prev_approx = current_approx
        factorial_n = factorial(n)
        current_approx += ((0.5)**n)/(factorial_n)
        ea = ((current_approx - prev_approx)/current_approx)*100
        n += 1
        print(current_approx, ea)
        if current_approx - prev_approx == 0:
            break


def problem3o14(a):
    current_approx = a/2
    while True:
        prev_approx = current_approx
        current_approx = (prev_approx + (a/prev_approx))/2
        if current_approx - prev_approx == 0:
            print(current_approx)
            break
        

def problem3o6():
    sum = np.float32(0)
    for i in range(1, 10001):
        sum += 1/(i**4)
    print(sum)

    sum1 = np.float32(0)
    for i in range(10000, 0, -1):
        sum1 += 1/(i**4)
    print(sum1)


def quadratic_roots():
    a, b, c = 1, 3000.001, 3
    d = (b**2 - 4*a*c)**0.5
    print(d)
    print(d-b)
    print("x1 = ", (-2*c)/(b+d))   # -2c/(b+d)
    print("x1 = ", (-b+d)/(2*a))   # (-b+d)/2a
    print("x2 = ", (-b-d)/(2*a))   # (-b-d)/2a


def factorial(n):
    if n == 1:
        return 1
    else:
        fact = n*factorial(n-1)
        return fact


problem3o14(25)