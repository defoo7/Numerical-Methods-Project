def secant_method(fun, x0, x1, it):
    def f(x):
        return eval(fun, {"x": x})
    
    for i in range(it):
        f_x0 = f(x0)
        f_x1 = f(x1)

        if f_x1 - f_x0 == 0:
            print("error: division by zero")
            return None

        x2 = x1 - f_x1 * (x1 - x0) / (f_x1 - f_x0)
        x0 = x1
        x1 = x2

    print(f"Estimated root after {it} iterations: {x1}")
    return x1

secant_method("(x**3) - 5*x + 1", 0, 1, 3)
