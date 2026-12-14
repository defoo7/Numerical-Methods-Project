def newton_raphson_method(fun, dfun, x0, error_acceptable,):
    
    def f(x):
        return eval(fun, {"x": x})
    def df(x):
        return eval(dfun, {"x": x})
        
    x_current = x0
    error = float('inf')

    while error > error_acceptable:
    
        fun_value = f(x_current)
        dfun_value = df(x_current)
        
        if dfun_value == 0:
            print("No solution found.")
            return
        
        x_next = x_current - (fun_value / dfun_value)
        error = abs(x_next - x_current)
        if error < error_acceptable:
            print(f"Converged")
            return x_next
        
        x_current = x_next
    return x_current
print(f"Estimated root: {newton_raphson_method('23 - (x**3)', '-3*(x**2)', 3, 0.01)}")
