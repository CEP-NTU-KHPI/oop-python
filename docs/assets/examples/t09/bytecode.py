import dis
def func():
    a = "in function...)"
    try:
        a = "in try..."
    except (RuntimeError, ArithmeticError):
        a = "in runtime exception..."
    finally:
        a = "in finally..."

dis.dis(func)
