try:
    a=int(input("Enter a number: "))
    print(a)
except ValueError:
    print("Invalid input. Please enter a valid integer.")
else:
    print("Input is valid.")
finally:
    print("Execution completed.")   



try:
    a=int(input("Enter a number: "))
    n=10/a
    print(n)    
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
else:
    print("Division successful.")
finally:
    print("Execution completed.")



try:
    num(a,b)
except NameError:
    print("Error: The function 'num' is not defined.")  
else:
    print("Function executed successfully.")
finally:
    print("Execution completed.")



try:
    a=(input("Enter a number: "))
    print(a)
except TypeError:
    print("Invalid input. Please enter a valid integer.")
else:
    print("Input is valid.")
finally:
    print("Execution completed.")  




try:
    a=[1,2,3]
    print(a[5])
except IndexError:  
    
    print("Error: Index out of range.") 
else:
    print("Index is valid.")
finally:
    print("Execution completed.")


try:
    dictionary = {"name": "John", "age": 30}
    print(dictionary["gender"])
except KeyError:
    print("Error: Key not found in the dictionary.")
else:
    print("Key exists in the dictionary.")
finally:
    print("Execution completed. ")



try:
    import kavi.py
except ImportError:
    print("Error: Module not found.")
else:
    print("Module imported successfully.")
finally:
    print("Execution completed.")