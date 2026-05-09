import matplotlib.pyplot as plt

# - 0.1x**4 - 0.15x**3 - 0.5x**2 - 0.25x + 1.25

def compute_derivative(h):
    x_i1 = 0.5
    x_i0 = x_i1 - h
    x_i2 = x_i1 + h
    FD = (f(x_i2) - f(x_i1))/(h)
    BD = (f(x_i1) - f(x_i0))/(h)
    CD = (f(x_i2) - f(x_i0))/(2*h)
    true_value = -0.9125
    et = abs((CD-true_value)/true_value)

    print("FD : ", FD, " | ", "BD : ", BD, " | ", "CD : ", CD, " | ", "et : ", et)
    return et


def f(x):
    f = - 0.1*(x**4) - 0.15*(x**3) - 0.5*(x**2) - 0.25*x + 1.25
    return f


h = 1
X = []
Y  =[]
for i in range(11):
    print("h = ", h)
    et = compute_derivative(h)
    X.append(h)
    Y.append(et)
    h = h/10
plt.plot(X, Y, marker='o', linestyle='-', color='blue')
plt.xlabel('step size')
plt.ylabel('error')
plt.xscale('log')
plt.yscale('log')
plt.xlim(1e-10, 1e0)
plt.ylim(1e-12, 1e0)

plt.show()
