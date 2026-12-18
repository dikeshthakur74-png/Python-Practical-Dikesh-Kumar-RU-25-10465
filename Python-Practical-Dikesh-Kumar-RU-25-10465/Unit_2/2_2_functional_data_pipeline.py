# Name: Dikesh Kumar | Roll No: RU-25-10465 | Unit: 2 | Question: 2.2
# Functional Data Pipeline & Recursive Toolkit

operations = 0  # global operation counter

def factorial(n):
    if n < 0: raise ValueError("Factorial is not defined for negative numbers")
    return 1 if n <= 1 else n * factorial(n - 1)

def fibonacci(n):
    if n < 0: raise ValueError("Enter a non-negative number")
    return n if n <= 1 else fibonacci(n - 1) + fibonacci(n - 2)

def recursive_sum(values):
    return 0 if not values else values[0] + recursive_sum(values[1:])

def binary_search(items, target, low=0, high=None):
    if high is None: high = len(items) - 1
    if low > high: return -1
    mid = (low + high) // 2
    if items[mid] == target: return mid
    if target < items[mid]: return binary_search(items, target, low, mid - 1)
    return binary_search(items, target, mid + 1, high)

def add(a, b=0):  # default argument
    return a + b

def show_details(*, name, course):  # keyword-only arguments
    print(f"Name: {name}, Course: {course}")

def count_operation():
    global operations
    operations += 1

def pipeline(numbers):
    clean = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    squared = list(map(lambda x: x ** 2, evens))
    discounted = list(map(lambda x: round(x * 0.90, 2), squared))
    return clean, evens, squared, discounted

while True:
    print("\\n1 Factorial  2 Fibonacci  3 Recursive sum  4 Binary search")
    print("5 Function arguments/scope  6 Data pipeline  0 Exit")
    choice = input("Choice: ").strip()
    try:
        if choice == "0": break
        if choice == "1":
            n = int(input("n: ")); print("Factorial:", factorial(n)); count_operation()
        elif choice == "2":
            n = int(input("Position n: ")); print("Fibonacci:", fibonacci(n)); count_operation()
        elif choice == "3":
            nums = list(map(int, input("Enter integers separated by spaces: ").split()))
            print("Recursive sum:", recursive_sum(nums)); count_operation()
        elif choice == "4":
            nums = sorted(map(int, input("Enter integers separated by spaces: ").split()))
            target = int(input("Target: "))
            print("Sorted list:", nums, "| Index:", binary_search(nums, target)); count_operation()
        elif choice == "5":
            print("add(5):", add(5), "| add(5, 3):", add(5, 3))
            show_details(name="Student", course="Python")
            count_operation()
        elif choice == "6":
            nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
            print("Clean, evens, squared, 10% discounted:", pipeline(nums)); count_operation()
        else:
            print("Invalid choice")
            continue
    except ValueError as error:
        print("Input error:", error)
print("Total operations executed:", operations)
