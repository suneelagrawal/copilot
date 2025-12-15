class PowersOfTwo:
    def __iter__(self):
        self.n = 1
        return self
    def __next__(self):
        #result = self.n
        self.n *= 2
        return self.n
    
for i in PowersOfTwo():
    if i > 20:
        break
    print(i)