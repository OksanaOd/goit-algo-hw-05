
def caching_fibonacci():
    #cтворення порожнього словника для кешу
    cache = {}

    def fibonacci(n):
        if n <= 0:
            return 0
        if n == 1:
            return 1
        #повертає результат, якщо він є у кеші
        if n in cache:
            return cache[n]
        #розрахунок  Фибоначчі
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        #повертання збереженного результату у кеші
        return cache[n]
    #повернення внутнішньої функції
    return fibonacci

fib = caching_fibonacci()


print(f"fib(0) дорівнює ",fib(0))
print(f"fib(1) дорівнює ",fib(1))
print(f"fib(2) дорівнює ",fib(2))
print(f"fib(3) дорівнює ",fib(3))
print(f"fib(4) дорівнює ",fib(4))
print(f"fib(5) дорівнює ",fib(5))
print(f"fib(6) дорівнює ",fib(6))