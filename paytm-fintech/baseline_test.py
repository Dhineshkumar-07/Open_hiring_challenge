"""Week 1 baseline test: Python, logic and data literacy. Run it yourself, without looking up answers."""
from datetime import datetime

QUESTIONS = [('What does 7 // 2 give in Python?', 'a) 3.5  b) 3  c) 4', 'b'), ('Which type is 12.50?', 'a) int  b) str  c) float', 'c'), ('What does len([4, 8, 15]) return?', 'a) 3  b) 15  c) 27', 'a'), ('Median of 9, 2, 5?', 'a) 2  b) 9  c) 5', 'c'), ('All UPI IDs are unique. This helps to', 'a) identify a payer  b) encrypt data  c) speed up Wi-Fi', 'a'), ('A blank amount in a table is', 'a) a duplicate  b) a missing value  c) an outlier', 'b'), ('True and not False is', 'a) True  b) False  c) Error', 'a'), ('Which should never be shared?', 'a) Shop name  b) OTP  c) City', 'b'), ('range(1, 4) produces', 'a) 1,2,3,4  b) 0,1,2,3  c) 1,2,3', 'c'), ('Git is used for', 'a) version control  b) image editing  c) antivirus', 'a')]

name = input("Your name: ")
score = 0
wrong = []
for number, (question, options, answer) in enumerate(QUESTIONS, 1):
    print(f"\nQ{number}. {question}")
    print(options)
    if input("Answer (a/b/c): ").strip().lower() == answer:
        score += 1
    else:
        wrong.append(number)

result = (f"Python, logic and data literacy\nName: {name}\nDate: {datetime.now():%d-%m-%Y %H:%M}\n"
          f"Score: {score}/{len(QUESTIONS)}\nQuestions to revise: {wrong or 'none'}\n")
print("\n" + result)
with open("baseline_results.txt", "a") as f:
    f.write(result + "\n")
print("Saved to baseline_results.txt")
