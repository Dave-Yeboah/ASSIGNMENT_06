text = input("Enter a statement or text: ")
num_characters = len(text)

words = text.split()
num_words = len(words)

num_sentences = text.count('.') + text.count('!') + text.count('?')


print(f"--- Analysis Results ---")
print(f"Characters: {num_characters}")
print(f"Words: {num_words}")
print(f"Sentences: {num_sentences}")
print(f"----------------------")
