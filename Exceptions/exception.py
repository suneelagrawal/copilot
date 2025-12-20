try:
    d = {}
    d['Hello']
    1 / 0
except ZeroDivisionError as e:
    print("Error:", e)
    print(type(e))
except Exception as e:
    print("Some other error occurred:", e)
    print(type(e))
finally:
    print("Execution completed")