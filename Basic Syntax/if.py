# and, not, or
# True, False


raining = True
temperature = 14

if not raining and temperature > 15:
    print("It's a nice day for a walk!")
elif not raining:
    print("at least it's dry")
else:
    print("Better stay inside, it's raining!")


mood = "happy" if not raining else "sad"
print("I am feeling", mood)