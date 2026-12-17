#!/usr/bin/env python3

numbers =  [2, 8, 9, 48, 8, 22, -12, 2]
new_numbers = []

for x in numbers:
    if x > 5:
        new_numbers.append(x + 2)

print(numbers)
print(set(new_numbers))