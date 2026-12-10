from typing import List

def read_integers() -> List[int]:
    numbers = input()
    print(type(numbers))
    number_list = numbers.split(",")
    print(type(number_list[0]))
    return number_list

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
