"""Week 1 baseline test: Programming and logic. Run it yourself, without looking up answers."""
from datetime import datetime

QUESTIONS = [('What does 10 % 3 give?', 'a) 1  b) 3  c) 0', 'a'), ('input() returns a', 'a) int  b) str  c) float', 'b'), ('Which loop suits an unknown number of repeats?', 'a) for  b) if  c) while', 'c'), ('x = 5; x += 2. x is', 'a) 52  b) 7  c) 5', 'b'), ('First index of a list is', 'a) 0  b) 1  c) -0.1', 'a'), ('5 > 3 and 2 > 4 is', 'a) True  b) Error  c) False', 'c'), ('Next term: 2, 4, 8, 16', 'a) 20  b) 32  c) 24', 'b'), ('break does what?', 'a) exits the loop  b) skips one turn  c) stops Python', 'a'), ('Which is cloud storage?', 'a) RAM  b) Google Drive  c) CPU cache', 'b'), ('git commit does what?', 'a) uploads to GitHub  b) deletes files  c) saves a snapshot locally', 'c')]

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

result = (f"Programming and logic\nName: {name}\nDate: {datetime.now():%d-%m-%Y %H:%M}\n"
          f"Score: {score}/{len(QUESTIONS)}\nQuestions to revise: {wrong or 'none'}\n")
print("\n" + result)
with open("baseline_results.txt", "a") as f:
    f.write(result + "\n")
print("Saved to baseline_results.txt")
