num = int(input("Enter the Number: "))
is_prime = True

if num > 1:
    for n in range(2, num):
        if (num % n) == 0:
            is_prime = False
            break

print("The even number is:",is_prime )
