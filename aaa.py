import random

def mask(word):
    if len(word) < 3:
        return '*' * len(word)
    i = random.randint(0, len(word) - 3)
    return word[:i] + '***' + word[i+3:]

with open("words.txt") as f:
    words = [line.strip() for line in f if line.strip()]

while True:
    word = random.choice(words)
    print(mask(word))
    while input() != word:
        pass
