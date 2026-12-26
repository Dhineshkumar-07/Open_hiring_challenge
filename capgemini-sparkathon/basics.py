"""Variables, data types and input/output."""
name = input("Student name: ")
marks = [float(input(f"Mark {i}: ")) for i in range(1, 4)]
average = sum(marks) / len(marks)
print(f"{name}, average = {average:.2f}")
print(type(name), type(marks), type(average))
