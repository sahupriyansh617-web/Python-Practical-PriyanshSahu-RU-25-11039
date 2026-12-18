# Name: Priyansh Sahu | Roll No: RU-25-11039 | Unit: 2 | Question: 2.2
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

def factorial(n):
    if n < 0:
        raise ValueError("Negative factorial is undefined")
    return 1 if n <= 1 else n * factorial(n - 1)

def recursive_sum(values):
    return 0 if not values else values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def greet(name="Student", message="Welcome"):
    return f"{message}, {name}!"

operations = 0
def run():
    global operations
    print("1.Fibonacci 2.Factorial 3.Recursive sum 4.Binary search 5.Function arguments 6.Data pipeline 0.Exit")
    while True:
        choice = input("Choice: ")
        if choice == "0":
            break
        try:
            if choice == "1":
                n = int(input("How many terms (0-20): "))
                if not 0 <= n <= 20:
                    raise ValueError
                print([fib(i) for i in range(n)])
            elif choice == "2":
                print(factorial(int(input("Number: "))))
            elif choice == "3":
                values = list(map(int, input("Numbers: ").split()))
                print(recursive_sum(values))
            elif choice == "4":
                values = sorted(map(int, input("Sorted-list values: ").split()))
                target = int(input("Target: "))
                print("Index:", binary_search(values, target))
            elif choice == "5":
                print(greet(), greet(name="Priyansh"), greet("Priyansh", "Hello"))
                local_note = "This variable is local to run()"
                print(local_note)
            elif choice == "6":
                values = list(map(float, input("Numbers: ").split()))
                clean = list(filter(lambda x: x >= 0, values))
                evens = list(filter(lambda x: x % 2 == 0, clean))
                transformed = list(map(lambda x: round((x * 0.9) ** 2, 2), evens))
                print("Clean:", clean, "Evens:", evens, "Discounted squares:", transformed)
            else:
                print("Invalid choice.")
                continue
            operations += 1
        except (ValueError, RecursionError) as error:
            print("Input error:", error)
    print("Total successful operations:", operations)

if __name__ == "__main__":
    run()
