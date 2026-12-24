# students = [("Aman", 85), ("Ravi", 70), ("Neha", 95)]
# students.sort(key=lambda x: x[1])
# print(students)
#
# # Used when sorting based on a particular property.
#
# A Better Example(from NeetCode):


def sort_words(words: list[str]) -> list[str]:
    # words.sort(key=len, reverse=True)
    # return words
    # return sorted(words, key=lambda k: len(k), reverse=True) # sorted based on length of words in descending order using lambda
    return sorted(
        words, key=len, reverse=True
    )  # sorted based on length of words without using lambda.
    # return sorted(words) # general sorting based on alphabetical order.


def sort_numbers(numbers: list[int]) -> list[int]:
    # numbers.sort(key=abs)
    # return numbers
    # return sorted(numbers, key=lambda num: abs(num)) # sorted based on absolute values using lambda func
    return sorted(
        numbers, key=abs
    )  # sorted based on absolute value without using lambda func.


print(
    sort_words(["Mango", "Apple", "Banana", "Guava", "Grapes", "Pomogrenate", "Pear"])
)
print(sort_numbers([5, 7, 2, 3, 1, 0, 8]))
