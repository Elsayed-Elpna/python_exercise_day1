while True:
    user_input = input("Enter numbers separated by spaces: ")
    try:
        parts = user_input.split()
        numbers = []
        for x in parts:
            number = int(x)
            numbers.append(number)
        if len(numbers) == 0:
            print("pls enter num")
            continue
        break
    except ValueError:
        print("pls space or num")

print(" list:", numbers)

total = sum(numbers)
average = total / len(numbers)
print("sum:", total)
print("average:", average)

maximum = max(numbers)
minimum = min(numbers)
print("max:", maximum, ", min:", minimum)

no_duplicates = list(set(numbers))
print("no duplicates:", no_duplicates)

asc = sorted(numbers)
desc = sorted(numbers, reverse=True)
print("Sorted (asc):", asc)
print("Sorted (desc):", desc)

even = []
odd = []
for n in numbers:
    if n % 2 == 0:
        even.append(n)
    else:
        odd.append(n)

print("even numbers:", even)
print("odd numbers:", odd)
