def add_two_numbers() -> int:
    user_input = input()
    list_of_strings = user_input.split(",")
    first_num = int(list_of_strings[0])
    second_num = int(list_of_strings[1])
    num_sum = first_num + second_num
    return num_sum



# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
