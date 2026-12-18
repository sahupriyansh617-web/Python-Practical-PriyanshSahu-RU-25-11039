# Name: Priyansh Sahu | Roll No: RU-25-11039 | Unit: 1 | Question: 1.1
import math

def prime_check(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def armstrong(n):
    digits = str(abs(n))
    return n >= 0 and sum(int(x) ** len(digits) for x in digits) == n

def palindrome(n):
    return str(n) == str(n)[::-1]

def gcd_lcm(a, b):
    g = math.gcd(a, b)
    return g, abs(a * b) // g if g else 0

def pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i) + " ".join(str(x) for x in range(1, i + 1)))

while True:
    print("\n1.Prime  2.Armstrong/Palindrome  3.GCD/LCM  4.Pyramid  5.Future  0.Exit")
    try:
        choice = int(input("Choice: "))
    except ValueError:
        print("Enter a valid integer.")
        continue
    if choice == 0:
        break
    elif choice == 1:
        try:
            n = int(input("Enter positive integer: "))
            if n < 1:
                raise ValueError
            print("Prime:", prime_check(n))
            print("Prime factors:", prime_factors(n))
        except ValueError:
            print("Invalid number.")
    elif choice == 2:
        try:
            n = int(input("Enter integer: "))
            print("Armstrong:", armstrong(n))
            print("Palindrome:", palindrome(n))
        except ValueError:
            print("Invalid number.")
    elif choice == 3:
        try:
            a, b = map(int, input("Enter two integers: ").split())
            g, l = gcd_lcm(a, b)
            print("GCD:", g, "LCM:", l)
        except ValueError:
            print("Enter exactly two integers.")
    elif choice == 4:
        try:
            rows = int(input("Rows (1-15): "))
            if not 1 <= rows <= 15:
                raise ValueError
            pyramid(rows)
        except ValueError:
            print("Rows must be between 1 and 15.")
    elif choice == 5:
        pass
        print("This option is reserved for a future feature.")
    else:
        print("Invalid choice.")
