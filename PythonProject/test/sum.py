def addition_of_numbers(*args):
    return sum(args)

print(addition_of_numbers(5, 10, 15))
print(addition_of_numbers(11, 14.3, 66))

def display_info(**kwargs):
    print(kwargs)

display_info(name="Bhagyashree", role="Automation Tester", experience=10)

def display_info(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

display_info(name="Anna", city="UK", skill="Python")

def example(*args, **kwargs):
    print("Positional:", args)
    print("Keyword:", kwargs)

example(100, 200, name="Bhagyashree", role="QA")


mylist = ['apple', 'banana', 'cherry']
mylist.insert(0, 'orange')
print(mylist[1])
mylist.append('Kiwi')
print(mylist)

class A:
    x = 10

print(A.x)