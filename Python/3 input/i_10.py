# 5. Count vowels in the original string
text = input("\nEnter a text : ")


text = text.lower()

vowel_count = 0
for char in text:
    if char in 'aeiou':
        vowel_count += 1

print("Number of vowels:", vowel_count)