class A:
    def who_am_i(self):
        print("I am A")

class B:
    def who_am_i(self):
        print("I am B")

class C(B,A):
    pass

c = C()
c.who_am_i()  # Should print "I am A" due to MRO

print(C.mro())  # Display the method resolution order