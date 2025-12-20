letters = (chr(i) for i in range(97, 123))

#print(list(letters))

for letter in letters:
    print(letter, end=' ')



for letter in letters:
    print(letter, end=' ') # This will not print anything since the generator is exhausted