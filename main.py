# from multiprocessing import Process
#
# def upper_case_letters():
#     word = "hello world"
#     for letter in word:
#         print(letter.upper())
#
# 
# def split_upper_lower():
#     word = "HeLLo wORlD"
#     upper_letters = []
#     lower_letters = []
#     for letter in word:
#         if letter.isupper():
#             upper_letters.append(letter)
#         elif letter.islower():
#             lower_letters.append(letter)
#     print("Upper letters:", upper_letters)
#     print("Lower letters:", lower_letters)
#
#
# def cube_numbers():
#     for number in range(1, 21):
#         print(number, "cubi", number ** 3)
#
#
# def split_even_odd():
#     even_numbers = []
#     odd_numbers = []
#     for number in range(1, 21):
#         if number % 2 == 0:
#             even_numbers.append(number)
#         else:
#             odd_numbers.append(number)
#     print("Juft numbers:", even_numbers)
#     print("Toq numbers:", odd_numbers)
#
#
# def dict_square_numbers():
#     numbers_dict = {}
#     for number in range(1, 11):
#         numbers_dict[number] = number ** 2
#     print("Diktlar:", numbers_dict)
#
#
# def dict_uppercase_letters():
#     word = "salom dunyo"
#     letters_dict = {}
#     for letter in word:
#         letters_dict[letter] = letter.upper()
#     print("LUg'at", letters_dict)
#
#
# def sum_numbers_while():
#     numbers = [1, 2, 3, 4, 5]
#     index = 0
#     total = 0
#     while index < len(numbers):
#         total += numbers[index]
#         index += 1
#     print("Yig'indisi (sonlarning ) :", total)
#
#
# def reverse_list():
#     my_list = [1, 2, 3, 4]
#     reversed_list = my_list[::-1]
#     print("TEskari ro'yxt :", reversed_list)
#
#
# def min_max_numbers():
#     numbers = [3, 7, 1, 9, 4]
#     print("Minimum qiymat:", min(numbers))
#     print("Maximum qiymmat:", max(numbers))
#
#
# def search_element():
#     numbers = [10, 20, 30, 40]
#     element = 30
#     if element in numbers:
#         print(element, "is in the list.")
#     else:
#         print(element, "is not in the list.")
#
#
# def remove_duplicates():
#     numbers = [1, 2, 2, 3, 4, 4, 5]
#     unique_numbers = list(set(numbers))
#     print("Unique numbers:", unique_numbers)
#
#
# def reverse_in_place():
#     my_list = [1, 2, 3, 4]
#     my_list.reverse()
#     print("TEskari roycaat", my_list)
#
#
# def find_longest_word():
#     words = ["salom", "dunyo", "python", "dasturlash"]
#     longest = max(words, key=len)
#     print("ENg uzun soz", longest)
#
#
# if __name__ == "__main__":
#     processes = [
#         Process(target=upper_case_letters),
#         Process(target=split_upper_lower),
#         Process(target=cube_numbers),
#         Process(target=split_even_odd),
#         Process(target=dict_square_numbers),
#         Process(target=dict_uppercase_letters),
#         Process(target=sum_numbers_while),
#         Process(target=reverse_list),
#         Process(target=min_max_numbers),
#         Process(target=search_element),
#         Process(target=remove_duplicates),
#         Process(target=reverse_in_place),
#         Process(target=find_longest_word)
#     ]
#
#     for process in processes:
#         process.start()
#
#     for process in processes:
#         process.join()
