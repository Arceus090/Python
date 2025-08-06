text = "apple banana"


text = text.lower()
vowel_count = text.count("a") + text.count("e")

vowel_count = 0
for char in text:
    if char in "aeiou":
        vowel_count += 1

print("Number of vowels:", vowel_count)
