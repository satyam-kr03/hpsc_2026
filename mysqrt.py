tol = 1.0E-7

def square_root(x):
    s = 1.
    for k in range(100):
        s_old = s
        s = 0.5*(s + x/s)
        print(f"At the {k}-th iteration, the value of s is {s}")
        if abs(s-s_old) < tol:
            break
    return s

x = 10000.

print(f"square root of {x} is {square_root(x)}")
