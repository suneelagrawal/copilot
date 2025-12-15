words1 = ["apple", "banana", "cherry"]

words2 = [w for w in words1]

print(words1)
print(words2)

words3 = [w for w in words1 if w != "banana"]
print(words3)

words4 = [w.upper() if len(w)>5 else w for w in words1]
print(words4)