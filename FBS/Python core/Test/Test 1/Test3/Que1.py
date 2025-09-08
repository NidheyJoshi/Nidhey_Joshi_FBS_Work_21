a = int(input("Enter how many prime numbers to print: "))
count = 0   # how many primes printed so far

for num in range(2, 1000):      # large enough range to find primes
    for i in range(2, num):     # check if num is divisible
        if num % i == 0:
            break
    else:                       # runs if no break → num is prime
        print(num, end=" ")
        count += 1
        if count == a:          # stop after printing 'a' primes
            break
