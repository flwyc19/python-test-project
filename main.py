# main_enter
def hello():
    print("=== GitHub Python Demo Project ===")
    print("Hello from cloud server!")

def calc_sum(a, b):
    return a + b

def factorial(n):
    """jiecheng"""
    if n <= 1:
        return 1
    return n * factorial(n-1)

if __name__ == "__main__":
    hello()
    result = calc_sum(10, 20)
    print(f"10 + 20 = {result}")
    print(f"5! = {factorial(5)}")
