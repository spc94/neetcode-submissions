def add_two_numbers() -> int:
    string_list = input().split(",")
    result=0
    for string in string_list:
        result += int(string)
    return result



# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
