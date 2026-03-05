thisdict = {
  "brand": "Ford",
  "electric": False,
  "year": 1964
}

def check_if_key_exists(key):
    return key in thisdict

def check_if_value_exists(value):
    return value in thisdict

print(check_if_key_exists("brand"))  # True
print(check_if_key_exists("color"))  # False

print(check_if_value_exists("Car")) # True
print(check_if_value_exists("TATA"))  # False


mydictionary = {
  "name": "Bhagyashree",
  "electric": False,
  "year": 1999,
  "colors": ["red", "white", "blue", "green", "pink"]
}
print(mydictionary.get("colors"))

shapes = ["circle", "square", "triangle", "rectangle", "hexagon"]
print(shapes)
