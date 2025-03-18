# string concatenation (how to put strings together)
# suppose we want a string that says "Hello, ______"

# dash_value = "ali"
# print("Hello, " + dash_value + "!") # Hello, ali! #first method by plus operator
# print("Hello, {}!".format(dash_value)) # Hello, ali! #second method by format method
# print(f"Hello, {dash_value}!") # Hello, ali! #third and straight forward method known as f-string


import utils.clients
import utils.http_session
import utils.transport
import utils.session
adj = input("Adjective: ")
verb1 = input("Verb: ")
verb2 = input("Verb2: ")
famous_person = input("famous person: ")
mad_lib = f"computer programming is so {adj}! It makes me so excited all the time I love to {verb1}. Stay hydrated and {verb2}, like you are {famous_person}"

print(mad_lib)
