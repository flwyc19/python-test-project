def hello():
    print("=== GitHub Python Demo Project ===")
    print("Hello from cloud server!")

def calc_sum(a, b):
    return a + b

if __name__ == "__main__":
    hello()
    result = calc_sum(10, 20)
    print(f"10 + 20 = {result}")
