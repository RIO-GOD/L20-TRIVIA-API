import requests
import random
import html

url = "https://opentdb.com/api.php?amount=10&category=9&type=multiple"
data = requests.get(url).json()["results"]
score = 0
print("Education quiz")
for i in range(len(data)):
    q = data[i]
    question = html.unescape(q["question"])
    correct = html.unescape(q["correct_answer"])
    options = []
    for answer in q ["incorrect_answers"]:
        options.append(html.unescape("answer"))
    options.append(correct)
    random.shuffle(options)
    print(f"question{i+1}.{question}")

    for j in range(len(options)):
        print(f"{j+1}.{options[j]}")