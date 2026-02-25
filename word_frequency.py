text = input("Enter text: ").lower()

words = text.split()
frequency = {}

for word in words:
    word = word.strip(".,!?;:\"'")
    frequency[word] = frequency.get(word, 0) + 1

print("\nWord Frequency:")
for word, count in frequency.items():
    print(f"{word} : {count}")
