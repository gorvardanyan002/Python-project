# Linear Search

# elements = [3, 8, 12, 6, 10, 2]
# element = 6
# for el in range (len(elements)):
#     if elements[el] == element:
#         print(el)


# 2) Binary Search

# elements = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# element = 80
# left = 0
# right = len(elements)
# while left <= right:
#     midle = (left + right) // 2
#     if elements[midle] == element:
#         print(midle)
#         break
#     elif elements[midle] < element:
#         left = midle + 1
#     else:
#         right = midle - 1


# 3)  Jump Search

# import math

# nums = [1, 3, 5, 7, 9, 11, 13, 15]
# i = 9
# n = len(nums)
# step = int(math.sqrt(n))
# prev = 0
# while nums[min(step, n) - 1] < i:
#     prev = step
#     step += int(math.sqrt(n))
#     if prev >= n:
#         print(-1)
# while prev < min(step, n):
#     if nums[prev] == i:
#         print(prev)
#     prev += 1


# 4) Bubble Sort

# nums = [5, 3, 8, 1]
# for i in range(len(nums)):
#     for j in range(len(nums) - 1):
#         if nums[j] > nums[j + 1]:
#             nums[j], nums[j + 1] = nums[j + 1], nums[j]
# print(nums)


# 5) Insertion Sort

# arr = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]

# for i in range(1, len(arr)):
#     key = arr[i]
#     j = i - 1

#     while j >= 0 and key < arr[j]:
#         arr[j + 1] = arr[j]
#         j -= 1

#     arr[j + 1] = key

# print(arr)


# 6) Selection Sort

# arr = [5, 3, 1, 4]
# for i in range(len(arr)):
#     min_index = i
#     for j in range(i + 1, len(arr)):
#         if arr[j] < arr[min_index]:
# #             min_index = j
#     arr[i], arr[min_index] = arr[min_index], arr[i]
# print(arr)

name = "Gor"
age = 23
print(f"Hello my name is {name} I am {age} years old")