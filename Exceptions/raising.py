class CustomException(Exception):
    pass

try:
    raise CustomException("This is an exception")
except CustomException as e:
    print("Caught CustomException:", e)