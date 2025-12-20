def fibonacci(n):
    """Return the nth Fibonacci number."""
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
<<<<<<< HEAD
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b
if __name__ == "__main__":
    n = 10
    print(f"The {n}th Fibonacci number is: {fibonacci(n)}")
=======
        return fibonacci(n-1) + fibonacci(n-2)
if __name__ == "__main__":
    num = 10
    print(f"Fibonacci of {num} is {fibonacci(num)}")
>>>>>>> fbec6acbf1f80ffb40cf9a1924a4b99385b536a6
