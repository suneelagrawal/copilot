#print(hash([1,2,3]))  # TypeError: unhashable type: 'list'
print(hash((1,2,3)))  # tuples are hashable if they contain only hashable types
print(hash("Hello"))
print(hash(42))
#print(hash((1,2,[]))) # TypeError: unhashable type: 'list'