print("heyyyyyyyyyyyy")
string = "My name is Siri Katari"

first_name = "Siri"
last_name = "Katari"

full_name = first_name + " " + last_name

long_dash = "-" * 30

len(long_dash)
len(full_name)

age = 22

can_vote = age >= 18

score = 5
score += 95

name = "Siri"
greeting = f"Hello {name}!"
message = "Where are you?"

name.upper()
name.lower()
message.title()

msg = "I love Python Programming"

msg.startswith("I")
msg.endswith("Programming")
print("python" in msg)

msg.find("love")
msg.count("love")

new_msg = msg.replace("Python", "R")

temperature = 35
if temperature>30:
    print("It's very hot!!!")
elif temperature>25:
    print("It's hot!")
else:
    print("It's nice weather!")

has_ticket = False
age = 15

if has_ticket:
    if age>=18:
        print("Enjoy the movie!")
    else:
        print("Needs supervision!")
else:
    print("Please buy a ticket!")

for i in range(5):
    print("loop!")

for i in range(5):
    print(i)

for i in range(1,6):
    print(i)

for i in range(0,11,2):
    print(i)

has_license = True
my_list = ["Max", 27, has_license, "Red Bull"]

name = my_list[0]
age = my_list[1]
license_status = my_list[-2]
team = my_list[-1]

my_list[0] = "Max Verstappen"
my_list.append("Alice")
my_list.remove("Alice")
my_list.remove(my_list[0])
my_list.append(my_list[0])
my_list.remove(my_list[-1])

my_list.remove(my_list[-1])
my_list[0] = "Max Verstappen"

my_list.insert(1, True)
len(my_list)
my_list.count(27)
my_list.index("Red Bull")

my_list.reverse()

list_my = my_list[::-1]
new_list = my_list.copy()

my_list[0:2]


my_dict = {"name": "Max Verstappen",
           "age" : 27,
           "team" : "Red Bull"}

my_dict["age"]
my_dict["name"]
my_dict["team"] = "Oracle Red Bull Racing"

my_dict["license"] = True
del my_dict["license"]

my_dict.values()
my_dict.keys()
my_dict.items()

my_dict.update({"age" : 28, "team": "Oracle Red Bull"})


my_tuple = ()

point = (3,5)
colors = ("Red", "Blue", "Orange")

point[0]
colors[0]

colors[0] = "Yellow"

colors[0:2]

my_set = set()

numbers = {1,2,3,4,5}
fruits = set(["Apple", "Banana", "Orange"])

scores = [30, 67, 67, 68, 45]
unique = set(scores)



def greet():
    print("Hello, Welcome back!")
    pass

greet()
greet()
greet()


def check_weather():
    temperature = 26
    if temperature > 25:
        print("It's Hot!")
    else:
        print("It's fine!")
    
check_weather()

def greet(first_name, last_name):
    print(f"Hello, {first_name} {last_name}!")

greet("Alice")
greet(first_name="Bob", last_name="Bob")
greet(last_name="Bob", first_name="Bob")
greet("Max", "Verstappen")

def greet(last_name, first_name = "Lando"):
    print(f"Hello, {first_name} {last_name}!")

greet("Norris")
greet(last_name="Norris")

def calculate_total(price, tax_rate, discount):
    tax = price * tax_rate
    final_price = price + tax - discount
    print(f"Total: ${final_price}")

calculate_total(100, 0.03, 30)

discount = 20
def calculate_total(price):
    tax_rate = 0.03
    discount = 10
    tax = price * tax_rate
    final_price = price + tax - discount
    print(f"Total: ${final_price}")

calculate_total(price = 100)

discount

def add_print(a,b):
    print(a+b)

add_print(25, 25)

def add_return(a,b):
    return a+b

result = add_return(25,25)
result + 25

def calculate_area(height, width):
    area = height * width
    area = area * 1.05
    return area

room_area = calculate_area(20, 20)
print(f"Room Size is {room_area} sq ft")


def double(number):
    return number * 2

result = double(5)

total = double(5) + double(3)

print(double(10))

if double(6)>15:
    print("Big Number")
else:
    print("Small Number")

def simple_function():
    numbers = [1, 2, 3, 4, 5]
    first_number = numbers[0]
    last_number = numbers[-1]
    return first_number, last_number

f, l = simple_function()

try:
    result = 10/0
except:
    print("Hi there!")


class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

class Cat:
    def __init__(self, name, color):
        self.name = name
        self.color = color

jerry = Dog(name = "Jerry", breed = "Husky")
jerry.breed


class APIConfig:
    def __init__(self, api_key, model = "gpt-3.5-turbo", max_tokens = 100):
        self.api_key = api_key
        self.model = model
        self.max_tokens = max_tokens
        self.base_url = "https:/api.openai.com/v1"

dev_config = APIConfig("sk-dev-key", max_tokens=50)
prod_config = APIConfig("sk-prod-key", model = "gpt-4", max_tokens= 1000)

print(dev_config.model)
print(prod_config.model)
print(prod_config.max_tokens)


class DataValidator:
    def __init__(self):
        self.errors = []

    def validate_email(self, email):
        if "@" not in email:
            self.errors.append(f"Invalid email: {email}")
            return False
        return True
    
    def validate_age(self, age):
        if age<0 or age>150:
            self.errors.append(f"Invalid age: {age}")
            return False
        return True
    
    def get_errors(self):
        return self.errors
    
validator = DataValidator()

validator.validate_email("bad-email")
validator.validate_age(167)

print(validator.get_errors())


class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print("Bark!!!")

jerry = Dog("Jerry")
jerry.name
jerry.bark()

class Animal:
    def __init__(self,name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating"
    
    def sleep(self):
        return f"{self.name} is sleeping"
    
class Dog(Animal):
    def bark(self):
        return f"{self.name} is barking"
    
my_dog = Dog("buddy")
my_dog2 = Dog(name="max")

print(my_dog.eat())
print(my_dog2.sleep())
print(my_dog.bark())