# AI ML WEEK 2

1. Instance Variables and Instance Methods

       Instance Variables. Defined inside methods (typically __init__) using self.variable_name, these
        store data unique to a specific object.

       Instance Methods. Functions defined inside a class that take self as their first parameter,
        allowing them to read or update the object's instance variables.

class BankAccount:

  def __init__(self, owner, balance):

    # Instance variables

    self.owner = owner

    self.balance = balance

  # Instance method

  def display_info(self):

    print(f"Owner: {self.owner}, Balance: ₹{self.balance}")

2. Creating Multiple Objects

       Independent Instances. Calling the class name like a function creates distinct objects in
        memory, each maintaining its own separate copy of the instance variables.

# Creating two separate objects from the same class

account1 = BankAccount("Aarav", 5000)

account2 = BankAccount("Priya", 12000)

account1.display_info() # Output: Owner: Aarav, Balance: ₹5000

account2.display_info() # Output: Owner: Priya, Balance: ₹12000

3. Passing Arguments to Methods
      Custom Inputs. You can define additional parameters after self in an instance method to accept
       external values when the method is called.

      Implicit self. Python automatically passes the object itself as self, so you only pass the remaining
       arguments inside the parentheses

class BankAccount:

  def __init__(self, owner, balance):

    self.owner = owner

    self.balance = balance

  # 'amount' is an argument passed to the method

  def deposit(self, amount):

    self.balance += amount

    print(f"Deposited ₹{amount}. New balance: ₹{self.balance}")

account1 = BankAccount("Aarav", 5000)

account1.deposit(1500) # Output: Deposited ₹1500. New balance: ₹6500

4. Using Methods to Perform Calculations

      Combining State and Inputs. Instance methods can combine an object's stored instance
       variables with passed arguments to compute and return results.

class BankAccount:

  def __init__(self, owner, balance):

    self.owner = owner

    self.balance = balance

  # Method performing a calculation and returning the result
  def calculate_interest(self, rate, years):

       interest = (self.balance * rate * years) / 100

       return interest

account2 = BankAccount("Priya", 12000)

earned = account2.calculate_interest(rate=6.5, years=2)

print(f"Interest earned: ₹{earned}") # Output: Interest earned: ₹1560.0

File                                                          Core Purpose

                                                              A command-line utility used to interact
                                                              with your project, such as running the
manage.py
                                                              development server, applying database
                                                              migrations, and creating apps.

                                                              The central configuration file storing
                                                              project-wide settings, including database
settings.py
                                                              connections, installed apps, middleware,
                                                              and security keys.

                                                              The URL router (table of contents) that
                                                              maps incoming web addresses (URL
urls.py
                                                              paths) to their corresponding view
                                                              functions.

                                                              The request handler containing the core
                                                              business logic; it processes user requests,
views.py
                                                              interacts with models, and returns HTTP
                                                              responses or HTML templates.

                                                              The database blueprint defining your data
models.py                                                     structure as Python classes, which Django
                                                              translates into database tables.
1. What is a Python function?

A Python function is a reusable block of organized code
designed to perform a specific task. You define it using the
def keyword, and it only runs when you call it by name,
helping you avoid repeating code.

def greet():

  print("Hello!")

greet() # Calls the function

2. What is the difference between a parameter and an
argument?

A parameter is the placeholder variable listed inside the
function definition, while an argument is the actual value
passed into the function when it is called.

def add(a, b): # 'a' and 'b' are PARAMETERS

  return a + b

add(3, 5)      # 3 and 5 are ARGUMENTS

3. What is the purpose of return?

The return statement exits a function and sends a computed
result back to the caller. Without return, a function performs
its actions and automatically gives back None, meaning you
cannot save or reuse its output in other parts of your
program.
def square(num):

  return num * num

result = square(4) # 'result' stores 16 for later use

4. What is an object in Python?

An object is a concrete instance of a class that bundles data
(attributes) and behavior (methods) together in memory. In
Python, almost everything—including numbers, strings, lists,
and functions—is an object.

text = "hello" # 'text' is a string object

text.upper() # .upper() is a method belonging to that object

5. Why do we use dictionaries for frequency counting?

Dictionaries store data as unique key-value pairs and provide
fast \(O(1)\) average-time lookups. This allows you to map
each distinct item (the key) directly to its count (the value)
and update it instantly in a single pass through your data.

items = ["apple", "banana", "apple"]

counts = {}
for item in items:

  counts[item] = counts.get(item, 0) + 1

# Result: {'apple': 2, 'banana': 1}
