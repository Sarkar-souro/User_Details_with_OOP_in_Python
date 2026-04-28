# User_Details_with_OOP_in_Python

This program demonstrates how Python uses **classes, constructors, objects, methods, and controlled execution flow** to run structured and scalable code.

This program is not just about taking user input and printing details.

-----------------------

It teaches:

- How objects are created  
- How constructors work  
- How instance variables store data  
- How methods work inside classes  
- How programs are structured  
- How Python controls execution flow  

-----------------------

## Why is this important?

Because this structure is used in:

1. Real-world projects  
2. APIs (Django / Flask)  
3. Automation scripts  
4. Large software systems  
5. Enterprise applications  

---

# User Details using OOP in Python

A simple yet professionally structured Python program demonstrating the fundamentals of **Object-Oriented Programming (OOP)** along with clean execution practices.

---

## Project Overview

This project showcases how a basic **User Details Program** can be designed using **industry-standard coding structure**.

It takes **name**, **age**, and **city** as input from the user, creates an object, and displays the entered details.

It focuses on writing clean, modular, and scalable Python code.

---

## Concepts Demonstrated

1. Class and Object Creation  
2. Constructor Method (`__init__`)  
3. Instance Variables  
4. Method Creation  
5. Function-based execution (`main()`)  
6. Controlled entry point (`if __name__ == "__main__"`)  
7. User Input Handling  

---

## Code Structure

```python
class UserProfile:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def show_details(self):
        print("Name :", self.name)
        print("Age :", self.age)
        print("City :", self.city)

def main():
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    city = input("Enter your city: ")

    obj = UserProfile(name, age, city)
    obj.show_details()

if __name__ == "__main__":
    main()
```

---

## Why This Structure Is Used

## Object-Oriented Design

Using a class helps organize code into reusable and scalable components.

It reflects how real-world applications are built.

---

## Constructor Usage

The `__init__` method ensures that object data is initialized automatically when an object is created.

---

## Clean Execution Flow

The `main()` function separates the program logic from execution, improving readability and maintainability.

---

## Safe Entry Point

The condition:

```python
if __name__ == "__main__":
```

ensures the script runs only when executed directly, preventing unintended execution when imported.

---

## Industry Relevance

This coding pattern is widely used in:

- Backend Development (Django, Flask)  
- Automation Scripts  
- Scalable Software Systems  
- Data Processing Applications  
- Enterprise Software  

---

## Skills Highlighted

- Clean Code Practices  
- Understanding of OOP Fundamentals  
- Code Organization & Structure  
- Execution Control in Python  
- User Input Handling  

---

## Example Output

```bash
Enter your name: Sourojit
Enter your age: 25
Enter your city: Kolkata

--- User Details ---
Name : Sourojit
Age  : 25
City : Kolkata
```

---

## Conclusion

This project demonstrates that even simple programs can be written using **professional coding standards**, forming a strong foundation for building complex applications.

---

## Author

Sourojit Sarkar  
Python Developer |