def catalogue(name, *args):
    print("Catalogue:", name)
    print("Number of items:", len(args))
    print("Type:", type(args))
    if len(args) > 0:
        print("First item:", args[0])
    for item in args:
        print("Item:", item)

catalogue("Laptops", "Mac", "PC", "Chromebook")

catalogue("Trees")