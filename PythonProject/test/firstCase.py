import json
import os

# with open("../testdata/employee.json") as json_file:
#     get_data = json.load(json_file)
#     print(get_data)
#
os.environ["TEST"] = "TEST ENVIRONMENT"
print(os.getenv("TEST"))

base_dir = os.path.dirname(__file__)  # folder where script exists
file_path = os.path.join(base_dir, "testdata", "employee.json")
print(file_path)

try:
    with open(file_path, "r") as file:
        data = json.load(file)
        print(data)  # prints JSON content

except FileNotFoundError:
    print("File could not be found to open for reading")

except json.JSONDecodeError:
    print("Invalid JSON format")

finally:
    print("Finally block executed")
