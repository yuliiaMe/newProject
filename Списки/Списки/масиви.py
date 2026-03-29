'''
#списки з даними
nums = [5, -6, 2.76, 9]
nums[0] = 34.3242
#print(nums[3] + 4)

nums2 = [5,7,3, [5, "Text", True]]
#print(nums2[-2])


nums.append(45) #додає один елемент у кінець списку
nums.insert(1, False) # False = 0, True = 1
#nums.extend(nums2)
nums.sort() #сортує список у порядку зростання
nums.reverse() #змінює порядок списку на зворотний
nums.pop() # видаляє елемент за вказаним індексом
nums.remove(9)
#nums.pop()
#nums.clear() #видаляє всі елементи зі списку
nums.count(3)
print(nums)
print(nums.count(3))
print(len(nums))
'''


'''
#Списки з циклами
nums = [5, 3, 2, 6.5]

for ele in nums:
    res = ele ** 2
    print(res)
'''

'''
#Практичне використання
user_count_hobby = int(input("Enter hobby number:"))

i = 0
hobby = []
while i < user_count_hobby:
    text = "Enter hobby " + str(i + 1) + ": "
    hobby.append(input(text))

    i += 1

print(hobby)
'''


shop = [3, 6, 3.5, 54, 456]
print(len(shop))
print(sum(shop))
print(max(shop))
print(sum(shop) / len(shop))

meow = 0
for ele in shop:
    if ele % 2 == 0:
        meow += 1
print(meow)

print(shop[::-1])

shop1 = [1, 0, 2, 0, 3]

shop1 = [x for x in shop1 if x != 0]

print(shop1)

wow = [1, 2, 2, 3, 3, 3, 4]

print(list(set(wow)))
