def greet(name):
    return f"Hello, {name}!"

if __name__ == "__main__":
    # ask the user for their name
    user_name = input("Enter your name: ")
    # call the function
    message = greet(user_name)
    # print the result
    print(message)
