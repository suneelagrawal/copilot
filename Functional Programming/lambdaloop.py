funcs = []

for i in range(5):
    funcs.append(lambda x=i: x)  # Capture the current value of i

for f in funcs:
    print(f())