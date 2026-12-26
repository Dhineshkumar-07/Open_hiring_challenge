"""Five condition and loop exercises."""
for n in (7, 10):
    print("1.", n, "is", "even" if n % 2 == 0 else "odd")

print("2. Sum 1 to 100:", sum(range(1, 101)))

fact = 1
for i in range(1, 6):
    fact *= i
print("3. Factorial of 5:", fact)

primes = [n for n in range(2, 51) if all(n % d for d in range(2, int(n ** 0.5) + 1))]
print("4. Primes up to 50:", primes)

number, reverse = 12345, 0
while number:
    reverse = reverse * 10 + number % 10
    number //= 10
print("5. Reverse of 12345:", reverse)
