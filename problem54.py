import numpy as np

file_path = '/Users/tasosxenakis/Downloads/0054_poker.txt'

try:
    with open(file_path, 'r', encoding='utf-8') as file:
        for i in range(5):
            contentlin5 = file.readline()
            print(contentlin5)

except FileNotFoundError:
    print(f"File not found: {file_path}")

except Exception as e:
    print(f"An error occured: {e}")


