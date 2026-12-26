"""Week 1 baseline test: Computing and digital safety. Run it yourself, without looking up answers."""
from datetime import datetime

QUESTIONS = [('Which unit is built for AI workloads?', 'a) NPU  b) SSD  c) PSU', 'a'), ('RAM is', 'a) permanent  b) temporary working memory  c) a processor', 'b'), ('Which is an operating system?', 'a) Chrome  b) Intel  c) Linux', 'c'), ('A .py file is', 'a) a Python script  b) a photo  c) a video', 'a'), ('Command to change folder', 'a) mk  b) cd  c) rm', 'b'), ('A strong password is', 'a) your birth date  b) 123456  c) long and unique', 'c'), ('A mail asks urgently for your OTP. This is', 'a) phishing  b) an update  c) a backup', 'a'), ('Before opening hardware you should', 'a) add water  b) switch off and unplug  c) remove the labels', 'b'), ('1 KB is about', 'a) 10 bytes  b) 1000000 bytes  c) 1000 bytes', 'c'), ('2FA means', 'a) two files  b) a second verification step  c) two fast apps', 'b')]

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

result = (f"Computing and digital safety\nName: {name}\nDate: {datetime.now():%d-%m-%Y %H:%M}\n"
          f"Score: {score}/{len(QUESTIONS)}\nQuestions to revise: {wrong or 'none'}\n")
print("\n" + result)
with open("baseline_results.txt", "a") as f:
    f.write(result + "\n")
print("Saved to baseline_results.txt")
