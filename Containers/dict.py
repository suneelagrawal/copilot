months = {
    "Jan": "January",
    "Feb": "February", 
    "Mar": "March",
}

print(months)
print(months["Feb"])

months["Apr"] = "April"
print(months)

months.update({"May": "May", "Jun": "June"})
print(months)

#for key in months:
 #   print(key, "->", months[key])

#for key in months.keys()    :
 #   print(key, "->", months[key])

#for value in months.values():
 #   print(value)
for item in months.items():
    print(item)

for (abbrev, name) in months.items():
    print(abbrev, "->", name)    

print("Feb" in months)
print("Jul" in months)