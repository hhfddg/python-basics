def add(a, b):
    return a + b


def is_even(n):
    return n % 2 == 0


def square(n):
    return n * n


def greet(name):
    print("你好，", name)


if __name__ == "__main__":
    print(add(3, 5))  # Output: 8
    print(is_even(4))  # Output: True
    print(square(6))  # Output: 36
    print(greet("骑"))
