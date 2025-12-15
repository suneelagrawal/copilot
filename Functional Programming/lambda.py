animals = ['cat', 'dog', 'RABBIT', 'hamster']

animals2 = list(map(lambda a: a[:3].lower(), animals))
print(animals2)