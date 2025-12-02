from calculator import add, multiply
from utils import say_hello, get_pi

def main():
    print(say_hello("Student!"))
    print(f"2 + 3 = {add(2, 3)}")
    print(f"4 × 5 = {multiply(4, 5)}")
    print(f"Число Пи ≈ {get_pi()}")

if __name__ == "__main__":
    main()