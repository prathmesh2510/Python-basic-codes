# # 6.WAP to Separate and store vowels and consonants element into two different lists.
# alphabets = ["q", "w", "e", "r", "t", "y", "u", "i", "o", "p", "a" , "s", "d", "f", "g", "h", "j", "k", "l", "z","x", "c", "v", "b", "n","m"]
# vowels_list = []
# consonants_list = []
# for i in alphabets:
#     if i == "a" or i == "e" or i == "i" or i == "o" or i == "u":
#         vowels_list.append(i)
#     else:
#         consonants_list.append(i)
# print(vowels_list)
# print(consonants_list) 

# # 7. Write a Python program that uses a for loop to print the multiplication table for a given number N.
# n = int(input("Enter the number: "))
# for i in range(1, 11):
#     print(i*n)

# # 8. Write a Python program that uses a for loop to count how many times a specific character appears in a string.
# x = "Hello World"
# c = "o"
# count = 0
# for i in x:
#     if i in x:
#         count +=1
# print(count)

# # 9. Write a Python program that uses a for loop to count how many vowels (a, e, i, o, u) appear in a given string (case-insensitive).
# c = "aeiou"
# x = input("Enter the sentence: ")
# count = 0
# for i in x:
#     if i == c:
#         count += 1
# print(count)

# # 10.Write a Python program to find the sum of all values in a dictionary (assuming all values are numeric).
# dict1 = {"Physics": 75, "Chemistry": 80, "Maths": 90, "English": 85, "Geography": 84, "Marathi": 77}
# total_sum = 0
# for value in dict1.values():
#     total_sum += value
# print(total_sum)

# # 11.Write a Python program that calculates the sum of even numbers from 1 to 100. Use a for loop to iterate through the numbers and a while loop to accumulate the sum.
# c = 1
# sum = 0
# for i in range(1, 101):
#     while i % 2 == 0:
#         sum += i
#         i += 1
# print(sum)

# 12.Write a Python program that uses a while loop to print the Fibonacci sequence up to a given number N. The Fibonacci sequence starts with 0 and 1, and the next number is the sum of the previous two.
# num = int(input("Enter the no: "))
# a = 0
# b = 1
# while a <= num:
#     print(a, end=" ")
#     a, b = b, a+b

# # false fibonacci series   
# num = int(input("Enter the no: "))
# a = 0
# b = 1
# while a <= num:
#     print(a, end=" ")
#     a = b
#     b = a+b 

# 13. Write a Python program that checks if a number is prime. (Hint: a prime number is only divisible by 1 and itself.)


# Assignments for Students-

# 1. Write a Python program that uses a while loop to print the numbers from 10 to 1 in descending order.
# i = 11
# while i > 1:
#     i-=1
#     print(i)

# # 2. Write a Python program that calculates the sum of all the numbers in a list using a for loop.
# numbers = [11,2,3,4,5,6,7,8,9,101]
# sum = 0
# for i in numbers:
#     sum += i
# print(sum)

# for i in range(len(numbers)):
#     sum += numbers[i]
# print(sum)

# # 3. Write a Python program that counts the number of digits in a given number using a while loop.
# num = 1234566788874
# count = 0
# while num > 0:
#     digit = num % 10
#     count += 1
#     num = num // 10
# print(count)
    
# # 4. Write a Python program that takes an integer as input and uses a while loop to reverse the digits of that number.
# num = int(input("Enter the number: "))
# rev_num = 0
# while num > 0:
#     digit = num % 10
#     rev_num = rev_num * 10 + digit
#     num = num // 10
# print(rev_num)

# # 5. Write a Python program that calculates the sum of digits of a given number using a while loop.
# num = int(input("Enter thw number: "))
# total = 0
# while num > 0:
#     digit = num % 10
#     total += digit
#     num = num // 10
# print(total)

# 6. Write a Python program that calculates the power of a number x raised to n (i.e., x^n) using a while loop.

# 7. Write a Python program that finds the common elements between two lists using a for loop.

# # 8. Write a Python program that generates and prints the first 10 multiples of 5 using a while loop.
# i = 1
# while i <= 10:
#     multi = i * 5
#     print(multi)
#     i += 1
    
# 9. Write a Python program that uses a for loop to find all anagrams of a given word from a list of words. An anagram is a word that can be formed by rearranging the letters of another word.


# Loops Assignments-
# While loop-
# # 1. Sum of digits of a number
# n = int(input("enter the number: "))
# total = 0
# while n> 0:
#     digit = n % 10
#     total += digit
#     n = n // 10
# print(total)

# 2. Reverse a number
# num = int(input("Enter the number: "))
# rev_num = 0
# while num > 0:
#     digit = num % 10
#     rev_num = rev_num * 10 + digit
#     num = num // 10
# print(rev_num)

# # 3. Check if a number is a palindrome
# num = int(input("Enter a number: "))
# original = num
# reverse = 0

# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num = num // 10

# if original == reverse:
#     print("Palindrome")
# else:
#     print("Not a palindrome")

# 4. Count the number of digits in a number
# num = int( input("enter the num"))
# count = 0
# while num > 0:
#     digit = num % 10
#     count += 1
#     num = num // 10
# print(count)

# 5. Print characters of string in reverse


# # For Loop--
# # 1. Iterate over a list and print elements
# num_list = [1,2,3,4,5,6,7,8,9,10]
# for num in num_list:
#     print(num)

# # 2. Print characters in a string
# char = "Dyammm"
# for ch in char:
#     print(ch)

# # 3. Find sum of all numbers in a list
# num = [1,2,3,4,5,6,7,8,9,10]
# total = 0
# for n in num:
#     tatal+=num
# print(total)

# # 4. Count vowels in a string
# text = input("enter the string: ")
# count = 0
# for ch in text:
#     if ch in "aeiou":
#         count += 1

# # 5. Square of each number in a list
# numbers = [1,2,3,4,5,6,7,8,9]
# for numb in numbers:
#     print(num*num)

# # 6. Convert list of strings to uppercase
# words = ["apple", "banana", "cherry"]
# for word in words:
#     print(word.upper())

# # 7. Iterate dictionary keys and values
# student = {"name": "Dhruv", "age": 20, "course": "CSE"}
# for key, value in student.items():
#     print(key, ":", value)
    
# # 8. Print index and value from a list
# n1 = [10, 20, 30, 40]
# for index, value in enumerate(n1):
#     print(index, value)

# # 9. Find common elements in two lists
lst1=["a","b","c","d","e"]
lst2=["x","y","d","a","e"]
c=[]
for i in lst1:
     if i in lst2:
          c.append(i)
print(c)
# # 10. print each character in a string except vowels
# text = input("Enter a string: ")
# for ch in text:
#     if ch.lower() not in "aeiou":
#         print(ch, end="")


sum = 0
for i in range(1, 101):
     while i % 2 == 0:
         sum += i
         i += 1
print(sum)

