# class keyword creates blueprint for objects
class UserProfile:

    # def keyword defines function / method
    # __init__ is constructor method that is automatically called when object is created. (dunder function/magic function)
    # self refers to current object
    # name, age, city are parameters
    def __init__(self, name: str, age: int, city: str):

        # storing values in instance variables
        self.name = name   # Store the value received in parameter 'name' into the object's variable 'self.name'
        self.age = age     # Store the value received in parameter 'age' into the object's variable 'self.age'
        self.city = city   # Store the value received in parameter 'city' into the object's variable 'self.city'

    # method to display object data
    def show_details(self):

        # print() shows output
        print("\n--- User Details ---")
        print("Name :", self.name)
        print("Age  :", self.age)
        print("City :", self.city)


# def creates a normal function
# main is user-defined function name that controls the flow of the program
def main():

    # input() takes keyboard input as string
    name: str = input("Enter your name: ")

    # int() converts string to integer
    age: int = int(input("Enter your age: "))

    city: str = input("Enter your city: ")

    # obj is object variable
    # UserProfile() creates object
    obj = UserProfile(name, age, city)

    # calling method using object
    obj.show_details()


# __name__ is a special built-in variable that stores current file name
# "__main__" means file runs directly
if __name__ == "__main__":  # a special block checks file execution

    # calling main function
    main()