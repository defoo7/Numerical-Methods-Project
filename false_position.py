def false_position(fun, xa, xb, it):
    def f(x):
        return eval(fun, {"x": x})

    if f(xa) * f(xb) >= 0:                                  
        print("The false position method will not work.")
        return                               # besection شبه يا حبايب

    for i in range(it):
        xr = xb - (f(xb) * (xa - xb)) / (f(xa) - f(xb))
    
        if f(xa) * f(xr) < 0:
                xb = xr
        elif f(xb) * f(xr) < 0:
                xa = xr
        else:
             print("something went wrong")
             return

        print(f"the lower boundary, xa, is {xa} and the upper boundary, xb, is {xb}")
false_position("x**3 + 4*(x**2) - 10", 1, 2, 5)