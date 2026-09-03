# # Write a function from scratch, from memory, that takes a list of dicts and returns them sorted by any key you choose.

# people = [
#     {"name": "James", "age": 45},
#     {"name": "Sofia", "age": 29},
#     {"name": "Alex", "age": 32},
#     {"name": "Maria", "age": 27},
# ]



# def sort_by_key(list_of_dicts, key):
#     sorted_list = sorted(list_of_dicts, key= lambda p: p[key])
#     return sorted_list

# print(sort_by_key(people, "age"))


# -------------------------------------------------------
# Problem 1 — basic try/except
# Write a function safe_divide(a, b) that returns a / b.
# If b is 0, catch the error and return None instead of crashing.
# Test it with (10, 2), (10, 0), and ("ten", 2).
# Each call should print the result or "division failed".

def safe_divide(a, b):
    try:
        return a / b
    except Exception as e:
        print(f"Division failed: {e}")
        return None

print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide("ten", 2))

# -------------------------------------------------------
# Problem 2 — specific exception types
# Write a function get_value(data, key) that:
# - Returns data[key] if it exists
# - If the key doesn't exist, prints "key not found" and returns None
# - If data is not a dict at all, prints "expected a dict" and returns None
# Test it with:
print("prob 2")
def get_value(data, key):
    try:
        return data[key]
    except KeyError:
        print("Key not found")
        return None
    except TypeError:
        print("expected a dict")
        return None


print(get_value({"name": "Alex"}, "name"))
print(get_value({"name": "Alex"}, "age"))
print(get_value("not a dict", "name"))



# -------------------------------------------------------
# Problem 3 — finally
# Write a function read_config(config):
# - Try to access config["host"] and config["port"]
# - Print "connecting to {host}:{port}" if both exist
# - If either key is missing, print "invalid config"
# - No matter what happens, always print "connection attempt finished"

config_good = {"host": "localhost", "port": 5432}
config_bad  = {"host": "localhost"}


def read_config(config):
    try:
        host = config["host"]
        port = config["port"]
        print(f"connecting to {host}:{port}")
    except KeyError:
        print("invalid config")
    finally:
        print("connection attempt finished")


read_config(config_bad)
read_config(config_good)

# -------------------------------------------------------
# Problem 4 — raise your own exception
# Write a function create_user(name, age) that:
# - Raises a ValueError if age is less than 0 or greater than 120
# - Raises a TypeError if name is not a string
# - Otherwise returns a dict {"name": name, "age": age}
# Wrap each test call in a try/except and print either the
# result or the error message.
# Test with: ("Alex", 32), ("Maria", -5), (42, 25)

def create_user(name, age):
    if age < 0 or age > 120: raise ValueError("IMPOSSIBLE AGE")
    if not isinstance(name, str): raise TypeError("NAME NEEDS TO BE STRING")
    return {"name": name, "age": age}

try:
    print(create_user("Alex", 32))
except Exception as e:
    print(e)

try:
    print(create_user("Maria", -5))
except Exception as e:
    print(e)

try:
    print(create_user(42, 25))
except Exception as e:
    print(e)

# -------------------------------------------------------
# SECTION 2 — read these broken scripts cold.
# For each one: write a comment saying what the error is,
# what line it's on, and what the fix is.
# THEN run each one to verify you were right.
# -------------------------------------------------------

# Broken script A
# def get_first_item(items):
#     return items[0]

# result = get_first_item([])
# print(result)

# index error because we are trying to access a value in the list that doesn't exist


# Broken script B
# user = {"name": "Alex", "age": 32}
# print(f"Hello {user["username"]}")

# KeyError there is no key "username"


# Broken script C
# def calculate_discount(price, discount):
#     return price - (price * discount / 100)

# total = calculate_discount("49.99", 10)
# print(f"Total: {total}")

# the price is a string so you'll get a typeerror maybe?

# -------------------------------------------------------
# Problem 5 — end to end (hardest)
# Write a function process_order(order) where order is a dict.
# It should:
# - Raise a ValueError if "item" key is missing
# - Raise a ValueError if "quantity" is less than 1
# - Raise a TypeError if "quantity" is not an int
# - Return a string: "Order confirmed: 3x coffee at $4.50 each"
#   (using the "item", "quantity", and "price" fields)
# Wrap test calls in try/except and print results or error messages.
# Test with:

#   {"quantity": 2, "price": 4.50}

def process_order(order):
    try:
        item = order["item"]
    except KeyError:
        raise ValueError("item key is missing")

    if not isinstance(order["quantity"], int): raise TypeError("quantity is not an int")
    if order["quantity"] < 1: raise ValueError("quantity less than 1")

    return f"Order confirmed: {order["quantity"]}x {order["item"]} at ${order["price"]} each"
try:
    print(process_order({"item": "coffee", "quantity": 3, "price": 4.50}))
except Exception as e:
    print(e)

try:
    print(process_order({"quantity": 3, "price": 4.50}))
except Exception as e:
    print(e)

try:
    print(process_order({"item": "coffee", "quantity": -1, "price": 4.50}))
except Exception as e:
    print(e)

try:
    print(process_order({"item": "coffee", "quantity": "three", "price": 4.50}))
except Exception as e:
    print(e)
        