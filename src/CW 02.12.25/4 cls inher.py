class A:

    @classmethod
    def WhoIam(cls):
        print(f"I am {cls.__name__}")

class B(A):
    pass

# A.WhoIam()
B.WhoIam()
# print(A.__name__)