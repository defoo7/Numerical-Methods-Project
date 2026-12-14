def bisection_method(fun, a, b, it):
    def f(x):
        return eval(fun, {"x": x})

    if f(a) * f(b) >= 0:
        print("the bisection method will not work")
        return

    for i in range(it):
        c = (b + a) / 2

        if f(a) * f(c) < 0:
            b = c
        elif f(b) * f(c) < 0:
            a = c
        else:
            print("something went wrong")
            return

    print(f"the lower boundary, a, is {a} and the upper boundary, b, is {b}")
bisection_method("x**3 + 4*(x**2) - 10", 1, 2, 5)