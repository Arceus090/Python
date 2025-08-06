with open("C:\\Users\\Predator\\Desktop\\Data Class\\python.txt", "r") as file:
    words = file.read().split()

word_count = {}
for word in words:
    word = word.strip().lower()
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1


most_word = ""
max_count = 0
for word in word_count:
    if word_count[word] > max_count:
        max_count = word_count[word]
        most_word = word

print(f"Most repeated word: '{most_word}' ({max_count} times)")
