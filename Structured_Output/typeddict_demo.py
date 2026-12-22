from typing import TypedDict 

class Person(TypedDict):

    name: str 
    age : int 

new_person: Person = {'name': "aman", "age": "27"} # age is string but act like int 

print(new_person) 

