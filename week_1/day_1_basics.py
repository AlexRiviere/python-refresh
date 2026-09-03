# print("hey there")

# a = 6
# b = "a"

# def convert(input): 
#     while input < 10:
#         print(input + a)
#         input += 1

# print(convert(a))



# l = [1, 2, 3, 4, 5]


# for i, x in enumerate(l):
#     print("i ==", i)
#     l[i] = l[i] * 2

# print(l)

# d = {
#     "a": 1,
#     "b": 2,
#     "c": 3,
# }
# print(d.items())

# for i, (k, v) in enumerate(d.items()):
#     print(i, k, v)



# a = "string"

# def reverse(input):
#     b = ""
#     for i in input:
#         b = i + b
#     return b

# print(reverse(a))



# DAY 1 PROBLEMS — solve each one, then run the file to check your output

# -------------------------------------------------------
# Problem 1 — f-strings
# Print: Alex scored 42.57 points
# The rounding must happen inside the f-string, not before it.

# name = "Alex"
# score = 42.5678

# print(name + " scored " + str(round(score, 2)))

# print(f'{name} scored {score:.2f} points')


# # -------------------------------------------------------
# # Problem 2 — list comprehension
# # Multiply every EVEN number by 3. One line only.
# # Expected: [6, 12, 18, 24]

# numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# even_return = []

# for i, v in enumerate(numbers):
#     if v%2 == 0:
#         print(v)
#         even_return.append(v * 3)

# print(even_return)


# result = [v * 3 for v in numbers if v%2 == 0]
# print(result)

# # -------------------------------------------------------
# # Problem 3 — dict iteration
# # Print: "The capital of France is Paris" for each pair.

# capitals = {"France": "Paris", "Japan": "Tokyo", "Brazil": "Brasilia"}

# for k, v in capitals.items():
#     print("The capital of " + k + " is " + v)


# # -------------------------------------------------------
# # Problem 4 — enumerate
# # Print only items at ODD indexes with their index.
# # Expected:
# # index 1: banana
# # index 3: date
# # index 5: fig

# fruits = ["apple", "banana", "cherry", "date", "elderberry", "fig"]

# for i, v in enumerate(fruits):
#     if i%2 != 0:
#         print("index " + str(i) + ": " + v)


# # -------------------------------------------------------
# # Problem 5 — combo
# # Print people aged 30+ with a counter (not the list index).
# # Expected:
# # 1. Alex (32) — engineer
# # 2. James (45) — manager

# people = [
#     {"name": "Alex", "age": 32, "job": "engineer"},
#     {"name": "Maria", "age": 27, "job": "designer"},
#     {"name": "James", "age": 45, "job": "manager"},
#     {"name": "Sofia", "age": 29, "job": "analyst"},
# ]

# x = 1

# for d in people:
#     if d["age"] > 30:
#         print(str(x) + ". " + d["name"] + " (" + str(d["age"]) + ") - " + d["job"])
#         x+= 1



# Problem 1 — Basic function
# Write a function greet(name, language) that returns (not prints) a greeting. If language is "spanish" return "Hola, {name}!", otherwise return "Hello, {name}!". Then call it and print the result.

def greet(name, language):
    if language.lower() == "spanish":
        return f"Hola, {name}!"
    else:
        return f"Hello, {name}!"

print(greet("Rico", "spanish"))
print(greet("Matt", "hungarian"))

# Problem 2 — Default argument
# Write a function multiply(a, b=2) that returns a * b. Call it three ways: with both arguments, with only a, and with a plus a keyword argument. Print all three results.

def multiply(a, b=2):
    return a * b

print(multiply(2, 4))
print(multiply(40))
print(multiply(a=3, b=5))



# Problem 3 — Function + list comprehension together
# Write a function filter_and_double(numbers, threshold) that returns a new list with every number above the threshold doubled. Call it with [3, 7, 1, 9, 4, 12] and threshold 5. Expected: [14, 18, 24].

def filter_and_double(numbers, threshold):
    return [v *2 for v in numbers if v > threshold]

print(filter_and_double([3, 7, 1, 9, 4, 12], 5))

# Problem 4 — Function operating on a list of dicts
# Write a function summarize(people) that takes a list of dicts (same people list from before) and returns the average age as a float rounded to 1 decimal place. Print the result.

people_list = [
    {"name": "Alex", "age": 32, "job": "engineer"},
    {"name": "Maria", "age": 27, "job": "designer"},
    {"name": "James", "age": 45, "job": "manager"},
    {"name": "Sofia", "age": 29, "job": "analyst"},
]

def summarize(people):
    sum_ages = 0
    for d in people:
        sum_ages += d["age"]
    print(f"{sum_ages / len(people):.1f}")
    return float(sum_ages / len(people))

print(summarize(people_list))