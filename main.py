from typing import List

def get_full_name(first_name: str, last_name: str):
    full_name = first_name.title() + " "  + last_name.title()
    return full_name

print(get_full_name("Shivansh", "Tandon"))

def get_name_with_age(name: str, age: int):
    name_with_age = name + " is this old: " + str(age)
    return name_with_age

print(get_name_with_age("Shivansh", 27))

def process_items(items: List[str]):
    for item in items:
        print(item)

#Union
def process_item(item: str | int):
    print(item)

# Possibly None
def say_hi(name: str | None=None):
    if name is not None:
        print(f"hey {name}")
    else:
        print("Hello Python")
    
say_hi("Shivansh")

class Person:
    def __init__(self, name: str):
        self.name = name

def get_person(one_person: Person): # one person is the instance of the class Person
        return one_person.name