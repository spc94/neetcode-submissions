from typing import List

def read_integers() -> List[int]:
    numbers = input()
    # print(type(numbers))
    input_list = numbers.split(",")
    number_list = list()
    for string in input_list: 
        number_list.append(int(string))
    # print(type(number_list[0]))
    return number_list

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
