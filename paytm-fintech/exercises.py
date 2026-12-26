"""Five condition and loop exercises on sample transactions."""
amounts = [250, 1200, -50, 8000, 499, 15000]

print("1. Valid and invalid")
for a in amounts:
    print(a, "valid" if a > 0 else "invalid")

total = 0
for a in amounts:
    if a > 0:
        total += a
print("2. Total of valid payments:", total)

print("3. Large payments (over 5000):", [a for a in amounts if a > 5000])

largest = amounts[0]
for a in amounts:
    if a > largest:
        largest = a
print("4. Largest payment:", largest)

balance, paid = 2000, 0
while balance >= 450:
    balance -= 450
    paid += 1
print("5. Bills paid:", paid, "Balance left:", balance)
