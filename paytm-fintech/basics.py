"""Variables, data types and input/output using a payment example."""
payer = input("Payer name: ")
amount = float(input("Amount (Rs): "))
count = int(input("Number of people splitting: "))
if amount <= 0 or count <= 0:
    print("Amount and people must be above zero.")
else:
    print(f"{payer} paid Rs {amount:.2f}")
    print(f"Each share: Rs {amount / count:.2f}")
    print(type(payer), type(amount), type(count))
