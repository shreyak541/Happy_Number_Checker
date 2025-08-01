def happy_number_checker(number):
    seen = set()
    while number != 1:
        if number in seen:
            return "It's NOT a Happy Number."
        seen.add(number)

        total = 0
        temp = number
        while temp > 0:
            digit = temp % 10
            total += digit ** 2
            temp //= 10
        number = total
    return "It's a Happy Number!"

print("                  Happy Number Checker                   ")
print("---------------------------------------------------------")

number = int(input("\nEnter a number: "))
print(happy_number_checker(number))