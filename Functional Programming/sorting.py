animals1 = ['cat', 'dog', 'rabbit', 'hamster']

animals2 = sorted(animals1, reverse=True, key=lambda s: len(s))

print(animals2)