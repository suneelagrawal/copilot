days = {
    "Mon": "Monday",
    "Tue": "Tuesday",
    "Wed": "Wednesday",
    "Thu": "Thursday",
    "Fri": "Friday",
    "Sat": "Saturday",
    "Sun": "Sunday",
}

del days["Wed"]
print("After deleting Wed:", days)
print(days.pop("Fri"))
print("After popping Fri:", days)
print(days.popitem())
print("After popping an item:", days)
#days.clear()
days = {}
print("After clearing:", days)