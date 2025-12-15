value = 12

match value:
    case 10|12:
        print("OK")
    case 15:
        print("Not OK")
    case _:
        print("Unknown value")