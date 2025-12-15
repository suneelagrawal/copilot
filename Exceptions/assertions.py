value = 11
try:
    assert value > 10, "Oh no!"
except AssertionError as e:
    print("AssertionError:", e)