#abstraction
'''class A():
    def method(self):
        pass
obj1=A()
obj1.method()'''

'''class A():
    def method(self):
        print("python class")
obj1=A()
obj1.method()'''

'''from abc import ABC,abstractmethod
class A(ABC):
    @abstarctmethod
    def method1(self):
        pass
obj1=A()
obj1.method1()'''

'''from abc import ABC,abstractmethod
class A(ABC):
    @abstractmethod
    def method1(self):
        pass
    def method2(self):
        print("method2 implemented")
    @abstractmethod
    def method3():
        pass
class B(A):
    def method1(self):
        print("method1 is implemented")
    def method3(self):
        print("method3 is implemented")
obj1=B()
obj1.method1()
obj1.method2()
obj1.method3()'''


