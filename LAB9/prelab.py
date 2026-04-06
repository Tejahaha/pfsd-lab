def safe_div(a,b):
    try:
        return a/b
    except ZeroDivisionError:
        return "Error: division by zero"
    except TypeError as e:
        return f"TypeError: {e}"
    finally:
        print("attempted")

print(safe_div(10,2))
print(safe_div(10,0))

class AgeError(Exception): pass

def validate(age):
    if not 0<=age<=150: raise AgeError(f"Invalid age: {age}")
    return age

try: validate(200)
except AgeError as e: print(e)
