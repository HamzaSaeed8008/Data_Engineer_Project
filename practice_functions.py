# def say_hello():
#     print("Hello Data Engineer")

# say_hello()

# def say_hello(name):
#     print("Hello", name)

# say_hello("Hamza")
# say_hello("Ali")

# def add(a, b):
#     return a + b

# result = add(2, 3)
# print(result)

import pandas as pd

def remove_duplicates(df):
    return df.drop_duplicates()

df = pd.DataFrame({"a": [1, 1, 2]})
print(len(df))
df = remove_duplicates(df)
print(len(df))

