class Word:
    def __init__(self, text):
        self.text = text

    def __add__(self, other):
        return Word(self.text + other.text)

    def __repr__(self):
        return f"Word({self.text!r})"
    
    def __str__(self):
        return self.text

w1 = Word("Hello, ")
w2 = Word("World!")

w3 = w1 + w2
print(w3)          # Uses __str__