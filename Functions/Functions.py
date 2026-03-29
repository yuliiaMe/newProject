'''
numbers = [3, -1, 5, 0, -7, 5, 3, 8]
target = 3
a = [1, 2, 3, 4]
b = [3, 4, 5, 6]


def sum_positive(numbers):
    total = 0
    for num in numbers:
        if num > 0:
            total += num
    return total
print(sum_positive(numbers))


def count_occurrences(numbers, target):
    count = 0
    for num in numbers:
        if num == target:
            count += 1
    return count

print(count_occurrences(numbers, target))

def find_indexes(numbers, target):
    indexes = []
    for i in range(len(numbers)):
        if numbers[i] == target:
            indexes.append(i)
    return indexes

print(find_indexes(numbers, target))

def reverse_list(lst):
    reversed_lst = []
    for i in range(len(lst) - 1, -1, -1):
        reversed_lst.append(lst[i])
    return reversed_lst

print(reverse_list(numbers))

def merge_lists_unique(a, b):
    result = []

    for num in a:
        if num not in result:
            result.append(num)

    for num in b:
        if num not in result:
            result.append(num)

    return result

print(merge_lists_unique(a, b))
'''

'''
lst = [10, -3, 5, 8, -2, 7]
words = ["apple", "banana", "pineapple", "grape", "pear"]


def filter_even_positions(lst):
    result = []
    for i in range(len(lst)):
        if i % 2 == 0:
            result.append(lst[i])
    return result

print(filter_even_positions(lst))


def filter_by_length(words, min_length):
    result = []
    for word in words:
        if len(word) > min_length:
            result.append(word)
    return result

print(filter_by_length(words, 5))


def numbers_greater_than_average(lst):
    averg = sum(lst) / len(lst)
    result = []
    for num in lst:
        if num > averg:
            result.append(num)
    return result

print(numbers_greater_than_average(lst))


def count_words_starting_with(words, letter):
    count = 0
    for word in words:
        if word.startswith(letter):
            count += 1
    return count

print(count_words_starting_with(words, "p"))


def remove_negatives(lst):
    result = []
    for num in lst:
        if num >= 0:
            result.append(num)
    return result

print(remove_negatives(lst))
'''

'''
lst = [3, 7, 2, 9, 7, 2]
words = ["apple", "banana", "kiwi", "strawberry"]
a = [1, 2, 3, 4]
b = [3, 4, 5, 6]


def find_min_max_difference(lst):
    return max(lst) - min(lst)

print(find_min_max_difference(lst))


def has_duplicates(lst):
    for i in range(len(lst)):
        if lst[i] in lst[i+1:]:
            return True
    return False

print(has_duplicates(lst))


def longest_word(words):
    longest = words[0]
    for word in words:
        if len(word) > len(longest):
            longest = word
    return longest

print(longest_word(words))


def count_unique_elements(lst):
    unique = []
    for num in lst:
        if num not in unique:
            unique.append(num)
    return len(unique)

print(count_unique_elements(lst))


def find_common_elements(a, b):
    result = []
    for num in a:
        if num in b and num not in result:
            result.append(num)
    return result

print(find_common_elements(a, b))
'''
'''
matrix = [
    [1, 2],
    [3, 4]
]

def matrix_sum(matrix):
    total = 0
    for row in matrix:
        for num in row:
            total += num
    return total
print(matrix_sum(matrix))

def flatten(matrix):
    result = []
    for row in matrix:
        for num in row:
            result.append(num)
    return result
print(flatten(matrix))
'''
n = 3

def multiplication_table(n):
    table = []
    for i in range(1, n + 1):
        row = []
        for j in range(1, n + 1):
            row.append(i * j)
        table.append(row)
    return table
print(multiplication_table(n))

lst = [1, 1, 2, 2, 2]

def count_pairs(lst):
    count = 0
    used = []

    for num in lst:
        if num not in used:
            pairs = lst.count(num) // 2
            count += pairs
            used.append(num)

    return count
print(count_pairs(lst))

lst = [1, 2, 3, 4]
target = 5

def find_all_pairs_with_sum(lst, target):
    result = []

    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if lst[i] + lst[j] == target:
                result.append((lst[i], lst[j]))

    return result
print(find_all_pairs_with_sum(lst, target))

lst = [1, 2, 3, 4]
k = 1

def rotate_list(lst, k):
    k = k % len(lst)
    return lst[-k:] + lst[:-k]
print(rotate_list(lst, k))

lst = [1, 2, 3, 4, 5]
size = 2

def chunk_list(lst, size):
    result = []
    for i in range(0, len(lst), size):
        result.append(lst[i:i+size])
    return result
print(chunk_list(lst, size))

lst = [1, 2, 3]

def running_sum(lst):
    result = []
    total = 0

    for num in lst:
        total += num
        result.append(total)

    return result
print(running_sum(lst))

def is_sorted(lst):
    for i in range(len(lst) - 1):
        if lst[i] > lst[i + 1]:
            return False
    return True
print(is_sorted(lst))

words = ["cat", "dog", "apple"]

def group_by_length(words):
    result = {}

    for word in words:
        length = len(word)

        if length not in result:
            result[length] = []

        result[length].append(word)

    return result
print(group_by_length(words))


