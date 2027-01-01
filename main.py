# num = int(input("Enter a number: "))
# cal = num%2
# print(f"Number is Odd: {bool(cal)}")


# age = int(input("Enter your age: "))
# print(f"{age}years = {age*365} days")


# minutes = int(input("Enter Minutes: "))
# print(f"{minutes} minutes is {minutes // 60}hours {minutes%60}minutes ")

# num = int(input("Enter Number: "))
# print(f"{num} : last digit is {num%10}")

#  comment added again
# role = input("Enter Role: ")
# age = int(input("Enter Age: "))

# role == "Student" and age < 21
# print(f"Eligible : {role.lower() == "student" and age < 21}")


# a = int(input("Enter number one: "))
# b = int(input("Enter number two: "))


# a = a + b
# b = a - b
# a = a - b


# print("a=", a)
# print("b=", b)


# is_Raining = False

# if is_Raining:
#     print("Raining Outside")
# else:
#     print("Not Raining")


# age = int(input("Enter your age: "))

# if age >= 18:
#     print("Eligible to vote")
# else:
#     print("Not Eligible to vote")


# n = int(input("Enter the number: "))

# if n == 1:
#     print("Sunday")
# elif n == 2:
#     print("Monday")
# elif n == 3:
#     print("Tuesday")
# elif n == 4:
#     print("Wednesday")
# elif n == 5:
#     print("Thursday")
# elif n == 6:
#     print("Friday")
# elif n == 7:
#     print("Saturday")
# else:
#   print("Please Enter between 1-7")


# age = 20
# id= True

# if age>18:
#   if id:
#     print("Entry")
#   else:
#     print("No Entry")
# else:
#   print("Underage")


# day = int(input("Enter number: "))

# match day:
#     case 1:
#         print("Sunday")
#     case 2:
#         print("Monday")
#     case 3:
#         print("Tuesday")
#     case 4:
#         print("Wednesday")
#     case 5:
#         print("Thursday")
#     case 6:
#         print("Friday")
#     case 7:
#         print("Saturday")
#     case _:
#         print("Enter Valid Number")


# num = int(input("Enter a number: "))
# if num%2 ==0:
#   print(f"Number {num} is Even.")
# else:
#   print(f"Number {num} is Odd.")


# ticket = 1000
# age = int(input("Enter Age: "))

# if age < 12:
#     print(f"Your ticket price is {ticket - ((ticket*10)/100)}")
# else:
#     print(f"Your ticket price is {ticket} ")


# marks = int(input("Enter Marks: "))

# if marks >= 90 and marks < 100:
#     print("Grade - 'O'")
# elif marks >= 80 and marks < 90:
#     print("Grade - 'A'")
# elif marks >= 65 and marks < 80:
#     print("Grade - 'B'")
# elif marks >= 35 and marks < 65:
#     print("Grade - 'C'")
# elif marks < 35 and marks >= 0:
#     print("Grade - 'F'")
# else:
#     print("Enter Valid Marks")


# num = int(input("Enter number: "))

# if num > 0:
#   print("Postive")
# elif num == 0:
#   print("Neutral")
# else:
#   print("Negative")


# a = int(input("Enter number A: "))
# b = int(input("Enter number B: "))
# c = int(input("Enter number C: "))


# if a >= b and a >= c:
#     print(f"{a} - A is greater")
# elif b >= a and b >= c:
#     print(f"{b} - B is greater")
# elif c >= a and c >= b:
#     print(f"{c} - C is greater")
# # elif a == b == c:
# #     print(f"All numbers are same")
# else:
#     print("Invalid")


# year = int(input("Enter year: "))

# if year % 4:
#     print(f"{year} is leap year.")
# else:
#     print(f"{year} is not a leap year.")


# a = int(input("Enter number A: "))
# b = int(input("Enter number B: "))
# choice = input("Enter Choice: ")

# match choice:
#     case "+":
#         print(f"Addition is {a + b}")
#     case "-":
#         print(f"Subtraction is {a - b}")
#     case "*":
#         print(f"Multiplication is {a * b}")
#     case "/":
#         if b == 0:
#             print("Cant divide by zero")
#         else:
#             print(f"Division is {a / b}")
#     case "%":
#         print(f"Remainder is {a % b}")
#     case _:
#         print("Invalid Choice")


# color = input("Enter signal color: ")

# if color == "red":
#     print("Stop")
# elif color == "yellow":
#     print("Get Ready")
# elif color == "green":
#     print("Go")
# else:
#     print("Invalid color")


# balance = 5000

# print("1. Check Balance")
# print("2. Deposit")
# print("3. Withdraw")
# print("4. Exit")

# choice = int(input("Enter your choice: "))

# if choice == 1:
#     print("Balance:", balance)

# elif choice == 2:
#     amount = int(input("Enter deposit amount: "))
#     balance = balance + amount
#     print("New balance:", balance)

# elif choice == 3:
#     amount = int(input("Enter withdrawal amount: "))

#     if balance >= amount:
#         balance = balance - amount
#         print("New balance:", balance)
#     else:
#         print("Insufficient balance")

# elif choice == 4:
#     print("Exit")

# else:
#     print("Invalid choice")


# user1 = input("Player 1 Enter Choice: ")
# user2 = input("Player 2 Enter Choice: ")


# if user1 == user2:
#     print("Draw")
# elif user1 == "rock" and user2 == "paper":
#     print("Print Player 2 Wins")
# elif user1 == "paper" and user2 == "rock":
#     print("Print Player 1 Wins")
# elif user1 == "scissor" and user2 == "paper":
#     print("Print Player 1 Wins")
# elif user1 == "paper" and user2 == "scissor":
#     print("Print Player 1 Wins")
# elif user1 == "rock" and user2 == "scissor":
#     print("Print Player 1 Wins")
# elif user1 == "scissor" and user2 == "rock":
#     print("Print Player 2 Wins")
# else:
#   print("Invalid Choice")


# while True:
#   string = input("Enter Pass: ")
#   if string=="raunak":
#     print("Matched")
#     break
#   else:
#     print("Not Matched")


# end = int(input("Enter the stop number: "))
# i = 0
# while i <= end:
#     print(i)
#     i = i + 1
#     if i == end:
#         break

# end = int(input("Enter the stop number: "))
# i = 0
# while i < end:
#     i = i + 1
#     if i % 2 ==0:
#       print(i)


# end = int(input("Enter the stop number: "))
# i = 0
# even = 0
# odd = 0
# while i < end:
#     if i % 2 == 0:
#         even = even + 1

#     else :
#         odd = odd + 1
#     i = i + 1

# print("Even", even)
# print("Odd", odd)


# i = 0
# while i < 10:
#     i = i + 1
#     if i == 5:
#         continue
#     print(i-1)


# n = int(input("Enter Number: "))
# i = 0
# while i <= 10:
#     print(f"{n} X {i} = {n*i}")
#     i = i + 1


# primes = []
# rangee = int(input("Enter Range: "))
# num = 2

# while num <= rangee:
#     i = 2
#     is_prime = True

#     while i < num:
#         if num % i == 0:
#             is_prime = False
#             break
#         i += 1

#     if is_prime:
#         primes.append(num)

#     num += 1

# print(primes)

# list = [1, 2, 3, 4, 2]
# sum = 0
# count = 0
# for i in list:
#     sum = sum + i
#     count = count + 1
# print("Sum: ", sum)
# print("Average: ", sum / count)

# while True:
#     print("1. Addition")
#     print("2. Subtraction")
#     print("3. Multiply")
#     print("4. Division")
#     print("5. Remainder")
#     print("6. Floor Division")
#     print("7. Power")
#     print("8. Factorial")
#     print("0. Exit")

#     choice = int(input("Enter your choice : "))

#     if choice == 1:
#         a = int(input("Enter 1st no. : "))
#         b = int(input("Enter 2nd no. : "))
#         print("Addition : ", a + b)

#     elif choice == 2:
#         a = int(input("Enter 1st no. : "))
#         b = int(input("Enter 2nd no. : "))
#         print("Subtraction : ", a - b)

#     elif choice == 3:
#         a = int(input("Enter 1st no. : "))
#         b = int(input("Enter 2nd no. : "))
#         print("Multiply : ", a * b)

#     elif choice == 4:
#         a = int(input("Enter 1st no. : "))
#         b = int(input("Enter 2nd no. : "))
#         if b == 0:
#             print("Cannot divide by zero")
#         else:
#             print("Division : ", a / b)

#     elif choice == 5:
#         a = int(input("Enter 1st no. : "))
#         b = int(input("Enter 2nd no. : "))
#         print("Remainder : ", a % b)

#     elif choice == 6:
#         a = int(input("Enter 1st no. : "))
#         b = int(input("Enter 2nd no. : "))
#         if b == 0:
#             print("Cannot divide by zero")
#         else:
#             print("Floor Division : ", a // b)

#     elif choice == 7:
#         a = int(input("Enter 1st no. : "))
#         b = int(input("Enter 2nd no. : "))
#         print("Power : ", a ** b)

#     elif choice==8:
#         a = int(input("Enter no. : "))
#         fac=1
#         for i in range(1,a+1):
#             fac=fac*i
#         print(fac)
#     elif choice==0:
#         break
#     else:
#         print("Invalid Choice")

# def printty(text):
#   print(text)


# printty("hello")


# def sum(a, b):
#   print ("SUM: ",a+b)

# sum(10 ,20)
# sum(20 ,20)
# sum(40 ,30)

# def pi():
#   return 3.14


# print(pi())


# def sum(a, b):
#   return a+b

# print(sum(10 ,20))


# def name(name= "r0ny"):
#   print("hello", name)

# name("raunak")
# name()

# a = int(input("Enter 1st no. : "))
# b = int(input("Enter 2nd no. : "))


# def calculator(a, b):
#     print("1. Addition")
#     print("2. Subtraction")
#     print("3. Multiply")
#     print("4. Division")
#     print("5. Remainder")

#     choice = int(input("Enter your choice : "))

#     if choice == 1:
#         print("Addition : ", a + b)
#     elif choice == 2:
#         print("Subtraction : ", a - b)
#     elif choice == 3:
#         print("Multiply : ", a * b)
#     elif choice == 4:
#         if b == 0:
#             print("Cannot divide by zero")
#         else:
#             print("Division : ", a / b)
#     elif choice == 5:
#         print("Remainder : ", a % b)
#     else:
#         print("Invalid Choice")


# calculator(a, b)


# def num(n):
#   print(n)
#   num(n-1)

# num(9)


# a = int(input("Enter no. : "))


# def factorial(a):
#     fac = 1
#     for i in range(1, a + 1):
#         fac = fac * i
#     print(fac)

# factorial(a)

# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * factorial(n - 1)


# num = int(input("Enter a number: "))

# print("Factorial:", factorial(num))


# square = lambda n: n * n
# print(square(8))

# add = lambda n, m: n + m
# print(add(8, 9))


# for i in range(1, 6):
#     for j in range(1, i + 1):
#         print("*", end=" ")
#     print()

# for i in range(5, 0, -1):
#     for j in range(i):
#         print("*", end=" ")
#     print()


# for i in range(0, 6):
#     for j in range(0, i ):
#         print(j +1, end=" ")
#     print()

# for i in range(5, 0 , -1):
#     for j in range(0, i ):
#         print(j +1, end=" ")
#     print()

# x = 1
# for i in range(1, 7):
#     for j in range(0, i):
#         print(x, end=" ")
#         x += 1
#     print()

# print("----------------------------------------------------------")

# x = 21
# for i in range(6, 0, -1):
#     for j in range(0, i):
#         print(x, end=" ")
#         x -= 1
#     print()


# n = int(input("Enter Number: "))
# sum = 0
# for i in range(0, n + 1):
#     sum = sum + i

# print(sum)

# n = int(input("Enter NO: "))

# for i in range(1, n + 1):

#     for j in range(n - i):
#         print(" ", end="")

#     for k in range(2 * i - 1):
#         print("*", end="")

#     print()

# n = int(input("Enter NO: "))
# count = 0
# if n == 0:
#     print(1)
# else:
#     while n > 0:
#         n //= 10
#         count = count + 1
#     print(count)

# n = int(input("Enter Number: "))

# reverse = 0

# while n > 0:
#     digit = n % 10
#     reverse = reverse * 10 + digit
#     n //= 10
# print(reverse)

# x = -121
# n = x
# reverse = 0
# if x < 0:
#     print(bool(False))
# while x > 0:
#     digit = x % 10
#     reverse = reverse * 10 + digit
#     x //= 10
# if n == reverse:
#     print(bool(True))
# else:
#     print(bool(False))


# class Rectangle:
#     def __init__(self, x, y, width, height):
#         self.x = x
#         self.y = y
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height


# rect = Rectangle(10, 20, 30, 40)
# print(rect.area())


# class Vector:
#     def __init__(
#         self,
#         x,
#         y,
#     ):
#         self.x = x
#         self.y = y

#     def getVector(self):
#         print(f"x = {self.x} y = {self.y} ")


# vec = Vector(10, 20)
# vec.getVector()


# class Shape:
#     def __init__(self, color):
#         self.color = color

#     def print_color(self):
#         print(self.color)


# class Rectangle(Shape):

#     def __init__(self, color, width, height):
#         super().__init__(color)
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height


# class Square(Rectangle):

#     def __init__(self, color, side):
#         super().__init__(color, side, side)


# s = Square("Blue", 5)
# r = Rectangle("Blue", 5, 9)

# print(r.area())
# s.print_color()
# print(s.area())


# n = int(input("Enter Number: "))

# prime = 0
# for i in range(1, n + 1):
#     if n % i == 0:
#         prime += 1

# if prime == 2:
#     print(f"{n} Prime No.")
# else:
#     print(f"{n} Not Prime No.")


# n = int(input("Enter Number: "))

# flag = 0
# for i in range(2, (n // 2) + 1):
#     if n % i == 0:
#         flag = 1
#         break

# if flag == 1:
#     print(f"{n} Not Prime No.")
# else:
#     print(f"{n} Prime No.")

# l = [2, 3, 5, 11, 9, 14, 18]
# mx = smax = float("-inf")
# mn = smin = float("inf")

# for i in l:
#     if i > mx:
#         smax, mx = mx, i
#     elif i > smax and i != mx:
#         smax = i

#     if i < mn:
#         smin, mn = mn, i
#     elif i < smin and i != mn:
#         smin = i

# print(f"MAX: {mx}")
# print(f"MIN: {mn}")
# print(f"SMAX: {smax}")
# print(f"SMIN: {smin}")


# num = int(input("Enter a Number: "))
# x = num
# reverse = 0
# sum = 0

# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     sum += digit
#     num //= 10

# print(f"Sum of Digits is: {sum}")


# if reverse == x:
#     print("Number is Palindrme")
# else:
#     print("Number is not a Palindrme")

# num = int(input("Enter a Number: "))
# x = num
# sum = 0
# n = len(str(num))
# while num > 0:
#     digit = num % 10
#     sum += digit**n
#     num //= 10

# if sum == x:
#     print("Number is Armstrong")
# else:
#     print("Number is not a Armstrong")


# a = int(input("Enter a number : "))
# z = a
# b = 0
# c = 0
# while a>0:
#     c+=1
#     a//=10
# a = z

# while a>0:
#     b = b + (a%10)**c
#     a//=10

# if b == z:
#     print("The number is armstrong.")
# else:
#     print("The number is not armstrong.")


# num = int(input("Enter a Number: "))
# sum = 0
# for i in range(1, num + 1):
#     sum = (num * (num + 1) // 2) ** 2

# print(f"Sum of Digits is: {sum}")


# for i in range(5, 0, -1):
#     for j in range(i, 0, -1):
#         print(j, end=" ")
#     print()

# n = 5
# for i in range(1, n + 1):
#     for j in range(n, i - 1, -1):
#         print(j, end=" ")
#     print()


# Dictionary
# dict = {
#     "KEY1": "VALUE1",
#     "KEY2": "VALUE2",
#     "KEY3": "VALUE3",
#     "KEY4": "VALUE4",
# }
# print(dict["KEY1"])

# 1.Array Sum


# def read_array():
#     n = int(input("Enter N: "))
#     arr = []
#     for i in range(n):
#         value = int(input("Enter element " + str(i + 1) + ": "))
#         arr.append(value)
#     return arr


# arr = read_array()
# total = 0
# for x in arr:
#     total = total + x
# print("Sum =", total)


#  2.Largest, Second Largest, Smallest, Second Smallest

# arr = read_array()

# largest = arr[0]
# smallest = arr[0]
# for x in arr:
#     if x > largest:
#         largest = x
#     if x < smallest:
#         smallest = x

# second_largest = None
# for x in arr:
#     if x < largest:
#         if second_largest is None or x > second_largest:
#             second_largest = x

# second_smallest = None
# for x in arr:
#     if x > smallest:
#         if second_smallest is None or x < second_smallest:
#             second_smallest = x

# print("Largest         =", largest)
# print("Second largest  =", second_largest)
# print("Smallest        =", smallest)
# print("Second smallest =", second_smallest)


# 3.Count Even and Odd

# arr = read_array()
# even = 0
# odd = 0
# for x in arr:
#     if x % 2 == 0:
#         even = even + 1
#     else:
#         odd = odd + 1
# print("Even numbers =", even)
# print("Odd numbers  =", odd)


# 4.Search element

# arr = read_array()
# key = int(input("Enter number to search: "))

# found = False
# for i in range(len(arr)):
#     if arr[i] == key:
#         print(key, " at ", i + 1)
#         found = True

# if not found:
#     print(key, "not  in array")


# 5.Reverse array

# arr = read_array()

# print("Reverse order:", end=" ")

# for i in range(len(arr) - 1, -1, -1):
#     print(arr[i], end=" ")
# print()

# print("Original array:", arr)


# 6.Remove duplicates

# arr = read_array()
# unique = []
# for x in arr:
#     if x not in unique:
#         unique.append(x)
# print("Array without duplicates:", unique)


# 7.Move zeros
# arr = read_array()

# result = []
# zero_count = 0

# for x in arr:
#     if x == 0:
#         zero_count = zero_count + 1
#     else:
#         result.append(x)

# for i in range(zero_count):
#     result.append(0)

# print("After moving zeros:", result)


# 8.Patterns

# Pattern 1
# size = 7
# mid = size // 2
# for row in range(size):
#     for col in range(size):
#         if row == mid or col == mid:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()


#  Pattern 2:
# n = 5
# for row in range(n):
#     for col in range(n):
#         if row == 0 or row == n - 1 or col == 0 or col == n - 1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()


# Pattern 3
# n = 5
# size = 2 * n - 1
# mid = n - 1
# for row in range(size):
#     for col in range(size):
#         distance = abs(row - mid) + abs(col - mid)
#         if distance == mid:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()


# Pattern 4
# n = 5
# for i in range(1, n + 1):
#     for s in range(n - i):
#         print(" ", end=" ")
#     for num in range(1, i + 1):
#         print(num, end=" ")
#     for num in range(i - 1, 0, -1):
#         print(num, end=" ")
#     print()


# Pattern 5
# n = 5
# for row in range(n):
#     for col in range(n):
#         if (row + col) % 2 == 0:
#             print(1, end=" ")
#         else:
#             print(0, end=" ")
#     print()


# 9. Count vowels, consonants, digits, special characters
# text = input("Enter a string: ")
# vowels = 0
# consonants = 0
# digits = 0
# special = 0

# for ch in text:
#     if ch.isalpha():
#         if ch.lower() in "aeiou":
#             vowels = vowels + 1
#         else:
#             consonants = consonants + 1
#     elif ch.isdigit():
#         digits = digits + 1
#     else:
#         special = special + 1

# print("Vowels             =", vowels)
# print("Consonants         =", consonants)
# print("Digits             =", digits)
# print("Special characters =", special)


# 10. Find all occurrences of a substring

# text = input("Enter the main string: ")
# sub = input("Enter the substring: ")

# count = 0
# for i in range(len(text) - len(sub) + 1):
#     if text[i:i + len(sub)] == sub:
#         count = count + 1
#         print("Found at index", i)

# print("Total occurrences =", count)


# 11. Reverse word
# sentence = input("Enter a sentence: ")
# words = sentence.split()

# result = ""
# for word in words:
#     reversed_word = ""
#     for ch in word:
#         reversed_word = ch + reversed_word
#     result = result + reversed_word + " "

# print(result.strip())


# 12. Longest , shortest word
# sentence = input("Enter a sentence: ")
# words = sentence.split()

# longest = words[0]
# shortest = words[0]

# for word in words:
#     if len(word) > len(longest):
#         longest = word
#     if len(word) < len(shortest):
#         shortest = word

# print("Longest word  =", longest)
# print("Shortest word =", shortest)

# print("-----------list-------------------------")
# l=[10,20,30,40]
# print(l)

# l.append(50)
# print(l)

# l.insert(3,500)
# print(l)

# l.remove(20)
# print(l)

# l.sort()
# print(l)

# l.reverse()
# print(l)

# print("-----------String-------------------------")
# str="Hello World"

# print(str.upper())
# print(str.lower())
# print(str.find("Hello"))
# print(str.split())
# print(str.replace("World","Mam"))

# 1. sum of 10 even nos
# sum = 0
# for i in range(1,11):
#   if i % 2 == 0:
#     sum += i
#     print(i)

# print(sum)

# 2. Squares
# s = int(input("Enter start  number: "))
# n = int(input("Enter end number: "))

# for i in range(s, s + n + 1):
#     print(i, " : ", i**2)

# 3. Reverse string
# s = input("Enter the string: ")
# print(s[::-1])

# 4. count vowels

# s = input("Enter the string: ")
# vow = "aeiou"

# count = 0
# for i in s.lower():
#   if i in vow:
#     count+=1

# print("Vowels: ", count)

# 5. duplicates from a list

# l = [1, 3, 4, 1, 3, 4, 6, 7, 6, 8]

# for i in range(len(l) - 1, -1, -1):
#     for j in range(i):
#         if l[i] == l[j]:
#             l.pop(i)
#             break

# print(l)

# 6. reverse a list

# l = [1,3,4,1,3,4,6,7,6,8]
# l.reverse()
# print(l)


# 7. pattern

# for i in range(1,6):
#   for j in range(1,i+1):
#     print("*", end=" ")
#   print()


# 8. pattern

# for i in range(1, 6):
#     if i % 2 == 1:
#         symbol = "*"
#     else:
#         symbol = "#"
#     space = 5 - i
#     stars = 2 * i - 1
#     print(" " * space, symbol * stars)

# 9. counts vowels count
# s= input("Enter String: ")
# vowels = "aeiouAEIOU"
# count=0
# hm={}
# for i in s:
#     if i in vowels:
#         hm[i] = hm.get(i, 0) + 1

# for i in hm:
#     print(i," : ",hm[i])


# for i in range(6):
#   for j in range(i):
#     print(chr(65+j), end=" ")
#   print()


# for i in range(5):
#   for j in range(i+1):
#     print(chr(65+i), end=" ")
#   print()

# num = 0
# for i in range(5):
#   for j in range(i+1):
#     print(chr(65+num), end=" ")
#     num += 1
#   print()
# num = 0
# for i in range(5):
#     print(" "*(5-i+1), end=" ")
#     for j in range(2*i+1):
#       print(chr(65+j), end=" ")
#     print()


# single linear linked list
# class Node:
#     def __init__(self, value):
#         self.data = value
#         self.next = None


# class SingleLinkedList:
#     def __init__(self):
#         self.head = None

#     def append(self, new_node):
#         if self.head == None:
#             self.head = new_node
#         else:
#             temp = self.head
#             while temp.next != None:
#                 temp = temp.next
#             temp.next = new_node

#     def print(self):
#         temp = self.head
#         while temp:
#             print(temp.data)
#             temp = temp.next

#     def insert_at_pos(self, pos, new_node):
#         if pos == 1:
#             new_node.next = self.head
#             self.head = new_node
#         else:
#             p = 1
#             temp = self.head
#             while p != pos - 1:
#                 temp = temp.next
#                 p += 1
#         new_node.next = temp.next
#         temp.next = new_node

#     def delete(self, value):
#         temp = self.head
#         prev = None
#         if temp.data == value:  # first node to delete
#             self.head = self.head.next
#         else:
#             while temp.data != value:
#                 prev = temp
#                 temp = temp.next
#                 if temp == None:
#                     print("Value is not Present in the list")
#                     return
#             prev.next = temp.next
#             temp = None


# list1 = SingleLinkedList()
# n1 = Node(10)
# n2 = Node(20)
# list1.append(n1)
# list1.append(n2)
# list1.append(Node(30))
# list1.append(Node(40))
# list1.insert_at_pos(3, Node(100))
# list1.delete(10)

# list1.print()
# print("---------------")
# list1.delete(2000)
# list1.print()


# str = "Raunak"
# count = 0
# for i in str.lower() :
#   if "a" in str:
#     count+= 1
# print(count)


# print the sum of last 4 elements of  the list
# find out the differenece between min and max element of the list
# insert a number in list , at 6th posi , this number must be 1/3 of number stored at 4th position


# last 4

# s = [1,2,34,5,5,6,7,7,8,8,8]


# print(f"Sum: {s[-1]+s[-2]+s[-3]+s[-4]}")


# # diffeerence in min max
# numbers = [10, 5, 25, 8, 15]

# min = min(numbers)
# max = max(numbers)

# difference = max - min

# print(difference)


# # insert at 6

# numbers = [10, 20, 30, 60, 50, 70, 80]

# number = numbers[3] / 3

# numbers.insert(5, number)

# print(numbers)


# import random


# students = {
#     101: {"Name": "Aditi", "Scores": [78, 85, 90]},
#     102: {"Name": "Rahul", "Scores": [45, 60, 50]},
#     103: {"Name": "Sneha", "Scores": [90, 88, 95]},
#     104: {"Name": "Karan", "Scores": [55, 72, 68]},
#     105: {"Name": "Priya", "Scores": [49, 51, 47]},
# }

# for sid, details in students.items():
#     avg = sum(details["Scores"]) / len(details["Scores"])
#     details["Average"] = avg
#     details["Passed"] = avg >= 50

# print("Students Who Passed: ")
# for sid, details in students.items():
#     if details["Passed"] == True:
#         print(details["Name"])

# # wap to guess a number and give reward
# user = int(input("Enter Number between 1 to 10 : "))
# num = random.randint(1,10)
# if user == num:
#   print("Yayyyyyyy")
# else:
#   print("asafdagghjkerfjgcdxsghjk")

# dict library

#  vowel with z
# s = input("Enter the Name: ")
# vowels = "aeiou"
# for i in s:
#     if i.lower() in vowels:
#         s = s.replace(i, "z")
# print(s)

#  list of numbers and string , accept from user , seperate the list from the max number , display the name in a desc order


# n = int(input("Enter the size of the List: "))
# list = []
# for i in range(0, n):
#     choice = input("Enter n for number and s for string: ")

#     if choice == "n":
#         value = int(input("Enter the number: "))
#         list.append(value)
#     else:
#         value = input("Enter the string: ")
#         list.append(value)

# print("Orignal List: ", list)

# numbers = []
# for i in list:
#     if type(i) == int:
#         numbers.append(i)

# maximum = max(numbers)
# indexofmax = list.index(maximum)

# l1 = list[:indexofmax]
# l2 = list[indexofmax:]

# print("List before maximum:", l1)
# print("List from maximum:", l2)


# numbers.sort(reverse=True)

# print("Numbers in descending order:", numbers)


# def solution():
#     class Node:
#         def __init__(self, data):
#             self.data = data
#             self.next = None

#     class LinkedList:
#         def __init__(self):
#             self.head = None

#         def create(self, values):
#             for value in values:
#                 self.insert(value, self.length())

#         def length(self):
#             count = 0
#             current = self.head
#             while current:
#                 count += 1
#                 current = current.next
#             return count

#         def insert(self, value, position):
#             new_node = Node(value)
#             if position <= 0 or self.head is None:
#                 new_node.next = self.head
#                 self.head = new_node
#                 return

#             current = self.head
#             index = 0
#             while current.next and index < position - 1:
#                 current = current.next
#                 index += 1

#             new_node.next = current.next
#             current.next = new_node

#         def traverse(self):
#             result = []
#             current = self.head
#             while current:
#                 result.append(str(current.data))
#                 current = current.next
#             return " ".join(result)

#         def middle(self):
#             slow = fast = self.head
#             if not slow:
#                 return None
#             while fast and fast.next:
#                 slow = slow.next
#                 fast = fast.next.next
#             return slow.data

#         def delete(self, value):
#             if not self.head:
#                 return

#             if self.head.data == value:
#                 self.head = self.head.next
#                 return

#             current = self.head
#             while current.next:
#                 if current.next.data == value:
#                     current.next = current.next.next
#                     return
#                 current = current.next

#         def reverse(self):
#             previous = None
#             current = self.head
#             while current:
#                 next_node = current.next
#                 current.next = previous
#                 previous = current
#                 current = next_node
#             self.head = previous

#         def consecutive_sums(self):
#             sums = []
#             current = self.head
#             while current and current.next:
#                 sums.append(str(current.data + current.next.data))
#                 current = current.next
#             return " ".join(sums)

#         def delete_first(self):
#             if self.head:
#                 self.head = self.head.next

#         def delete_last(self):
#             if not self.head:
#                 return
#             if not self.head.next:
#                 self.head = None
#                 return
#             current = self.head
#             while current.next.next:
#                 current = current.next
#             current.next = None

#     ll = LinkedList()
#     ll.create([1, 2, 3, 4, 5])

#     print("Linked List:", ll.traverse())

#     ll.insert(10, 2)
#     print("After Insertion:", ll.traverse())

#     print("Middle Node:", ll.middle())

#     ll.delete_first()
#     print("After Deleting First:", ll.traverse())

#     ll.delete_last()
#     print("After Deleting Last:", ll.traverse())

#     ll.delete(10)
#     print("After Deletion:", ll.traverse())

#     ll.reverse()
#     print("Reversed List:", ll.traverse())

#     print("Consecutive Sums:", ll.consecutive_sums())


# if __name__ == "__main__":
#     solution()


# # 1. Count vowels in a file
# with open("data.txt") as f:
#     text = f.read()
# count = sum(1 for ch in text.lower() if ch in "aeiou")
# print("Vowels:", count)


# # 2. Lines into a list; total, 2nd and 4th line
# with open("data.txt") as f:
#     lines = f.readlines()
# print("Total lines:", len(lines))
# if len(lines) >= 2:
#     print("2nd line:", lines[1].strip())
# if len(lines) >= 4:
#     print("4th line:", lines[3].strip())


# # 3. Sentence words list, longest word
# sentence = input("Enter a sentence: ")
# words = sentence.split()
# print(words)
# print("Longest word:", max(words, key=len))


# # 4. File words list
# with open("data.txt") as f:
#     words = f.read()
#     length = words.split()
# print("Total words:", len(length))
# print("Unique words:", set(length))

# def solution():
#     class Node:
#         def __init__(self, data):
#             self.data = data
#             self.next = None

#     class CircularLinkedList:
#         def __init__(self):
#             self.head = None
#             self.tail = None

#         def create(self, values):
#             for value in values:
#                 self.insert(value, self.length())

#         def length(self):
#             if not self.head:
#                 return 0
#             count = 1
#             current = self.head.next
#             while current is not self.head:
#                 count += 1
#                 current = current.next
#             return count

#         def insert(self, value, position):
#             new_node = Node(value)
#             if self.head is None:
#                 new_node.next = new_node
#                 self.head = self.tail = new_node
#                 return
#             if position <= 0:
#                 new_node.next = self.head
#                 self.tail.next = new_node
#                 self.head = new_node
#                 return
#             current = self.head
#             index = 0
#             while current is not self.tail and index < position - 1:
#                 current = current.next
#                 index += 1
#             new_node.next = current.next
#             current.next = new_node
#             if current is self.tail:
#                 self.tail = new_node

#         def traverse(self):
#             if not self.head:
#                 return ""
#             result = []
#             current = self.head
#             while True:
#                 result.append(str(current.data))
#                 current = current.next
#                 if current is self.head:
#                     break
#             return " ".join(result)

#         def middle(self):
#             if not self.head:
#                 return None
#             current = self.head
#             for _ in range(self.length() // 2):
#                 current = current.next
#             return current.data

#         def delete_first(self):
#             if not self.head:
#                 return
#             if self.head is self.tail:
#                 self.head = self.tail = None
#                 return
#             self.head = self.head.next
#             self.tail.next = self.head

#         def delete_last(self):
#             if not self.head:
#                 return
#             if self.head is self.tail:
#                 self.head = self.tail = None
#                 return
#             current = self.head
#             while current.next is not self.tail:
#                 current = current.next
#             current.next = self.head
#             self.tail = current

#         def delete(self, value):
#             if not self.head:
#                 return
#             if self.head.data == value:
#                 self.delete_first()
#                 return
#             current = self.head
#             while current.next is not self.head:
#                 if current.next.data == value:
#                     if current.next is self.tail:
#                         self.tail = current
#                     current.next = current.next.next
#                     return
#                 current = current.next

#         def reverse(self):
#             if not self.head:
#                 return
#             previous = self.tail
#             current = self.head
#             for _ in range(self.length()):
#                 next_node = current.next
#                 current.next = previous
#                 previous = current
#                 current = next_node
#             self.head, self.tail = self.tail, self.head

#         def consecutive_sums(self):
#             n = self.length()
#             if n < 2:
#                 return ""
#             sums = []
#             current = self.head
#             for _ in range(n):
#                 sums.append(str(current.data + current.next.data))
#                 current = current.next
#             return " ".join(sums)

#     cl = CircularLinkedList()
#     cl.create([1, 2, 3, 4, 5])
#     print("Circular List:", cl.traverse())

#     cl.insert(10, 2)
#     print("After Insertion:", cl.traverse())

#     print("Middle Node:", cl.middle())

#     cl.delete_first()
#     print("After Deleting First:", cl.traverse())

#     cl.delete_last()
#     print("After Deleting Last:", cl.traverse())

#     cl.delete(10)
#     print("After Deletion:", cl.traverse())

#     cl.reverse()
#     print("Reversed List:", cl.traverse())

#     print("Consecutive Sums:", cl.consecutive_sums())
#     print("Circular check:", cl.tail.next is cl.head)


# if __name__ == "__main__":
#     solution()


# # Double linear linked list
# class Node:
#     def __init__(self, value):
#         self.prev = None
#         self.data = value
#         self.next = None


# class DoubleLinkedList:
#     def __init__(self):
#         self.head = None

#     def append(self, new_node):
#         if self.head is None:
#             self.head = new_node
#             return
#         temp = self.head
#         while temp.next is not None:
#             temp = temp.next
#         temp.next = new_node
#         new_node.prev = temp

#     def display(self):
#         temp = self.head
#         while temp:
#             print(temp.data, end="->")
#             temp = temp.next
#         print()

#     def display_reverse(self):
#         if self.head is None:
#             print("Empty List!")
#             return
#         temp = self.head
#         while temp.next is not None:
#             temp = temp.next
#         while temp:
#             print(temp.data, end="->")
#             temp = temp.prev
#         print()

#     def insert_at_pos(self, pos, new_node):
#         if pos < 1:
#             print("Invalid position")
#             return
#         if pos == 1:
#             new_node.next = self.head
#             if self.head:
#                 self.head.prev = new_node
#             self.head = new_node
#             return
#         p = 1
#         temp = self.head
#         while temp and p != pos - 1:
#             temp = temp.next
#             p += 1
#         if temp is None:
#             print("Position out of range")
#             return
#         new_node.next = temp.next
#         new_node.prev = temp
#         if temp.next:
#             temp.next.prev = new_node
#         temp.next = new_node

#     def delete(self, value):
#         if self.head is None:
#             print("Empty List!")
#             return
#         temp = self.head
#         while temp and temp.data != value:
#             temp = temp.next
#         if temp is None:
#             print("Value is not Present in the list")
#             return
#         if temp.prev:
#             temp.prev.next = temp.next
#         else:
#             self.head = temp.next
#         if temp.next:
#             temp.next.prev = temp.prev

#     def reverse(self):
#         curr = self.head
#         prev = None
#         while curr:
#             nex_node = curr.next
#             curr.next = curr.prev
#             curr.prev = nex_node
#             prev = curr
#             curr = nex_node
#         self.head = prev

#     def first_last_node_del(self):
#         if self.head is None:
#             print("Empty List!")
#             return
#         if self.head.next is None:
#             self.head = None
#             return
#         self.head = self.head.next
#         self.head.prev = None
#         if self.head.next is None:
#             self.head = None
#             return
#         # remove last
#         temp = self.head
#         while temp.next is not None:
#             temp = temp.next
#         temp.prev.next = None


# list1 = DoubleLinkedList()
# list1.append(Node(10))
# list1.append(Node(20))
# list1.append(Node(30))
# list1.append(Node(40))
# list1.insert_at_pos(3, Node(100))
# list1.delete(10)

# list1.display()
# print("---------------")
# list1.delete(2000)
# list1.display()
# # list1.reverse()
# print("-------------------")
# list1.display()
# print("-----------------")
# list1.first_last_node_del()
# list1.display()
# list1.display_reverse()


# def greet(name):
#     print("Hello", name)


# n = int(input("Enter Number: "))
# m = int(input("Enter Number: "))


# def number(x, y):
#     return x % y

# print(number(n, m))


# n = int(input("Enter Number: "))


# def table(x):
#   for i in range(11):
#     print(f"{x} X {i} = {x*i}")


# table(n)


# def get_max(*num):
#   if len(num) == 0:
#     print(None)
#   max = num[0]
#   for i in num:
#     if i > num[0]:
#       max = i
#   print( max)

# get_max(12,3,3,4,15)


# def get_long(*str):
#     if len(str) == 0:
#         print(None)
#     max = str[0]
#     for i in str:
#         if i > str[0]:
#             max = i
#     print(max)


# get_long("hello", "hi", "r0ny", "raunak", "radheshyam", "radheshyan")


# class Node:
#     def __init__(self, value):
#         self.data = value
#         self.next = None


# class Stack:
#     def __init__(self):
#         self.top = None

#     def isEmpty(self):
#         return self.top is None

#     def push(self, node):
#         node.next = self.top
#         self.top = node

#     def pop(self):
#         if self.isEmpty():
#             print("Stack is Empty")
#         else:
#             temp = self.top
#             print("Popped Element", temp.data)
#             self.top = self.top.next
#             temp = None

#     def reverse(self):
#       temp = self.data
#       while temp:
#         st1.push(Node(temp.data))
#         temp = temp.next
        

#     def print(self):
#         temp = self.top
#         print("Stack Elements....")
#         while temp:
#             print(temp.data)
#             temp = temp.next


# st = Stack()
# st1 = Stack()

# st.push(Node(10))
# st.push(Node(20))
# st.push(Node(30))
# st.push(Node(40))
# st.push(Node(50))
# st.print()
# st.pop()
# st.pop()
# st.print()


# class Node:
#   def __init__(self, value):
#     self.data = value
#     self.next = None

# class LQ:
#   def __init__(self):
#     self.front = self.rear = None

#   def enqueue(self, node):
#     if self.rear:
#       self.rear.next = node
#       self.rear = node
#     else:
#       self.front = self.rear = node
#   def dequeue(self):
#     if self.front:
#       temp = self.front
#       self.front = self.front.next
#       if self.front == None:
#         self.rear = None
#         print("Now Queue is Empty")
#       temp = None
#     else:
#       print("Queue is Empty....!")
  
#   def print(self):
#     temp = self.front
#     while temp:
#       print(temp.data, end=" ")
#       temp = temp.next  

# q = LQ()
# q.enqueue(Node(39))
# q.enqueue(Node(94))
# q.enqueue(Node(46))
# q.enqueue(Node(374))
# q.enqueue(Node(35))
# q.enqueue(Node(392))
# q.dequeue()
# q.dequeue()
# q.dequeue()
# q.dequeue()
# q.dequeue()
# q.dequeue()
# q.print()

# W.A.P to reverse stack elements using queue.
# class Node:
#     def __init__(self,value):
#         self.data=value
#         self.next=None
# class Stack:
#     def __init__(self):
#         self.top=None
#     def push(self, new_node):
#         new_node.next=self.top
#         self.top=new_node
#     def pop(self):
#         if self.top is None:
#             return None
#         temp=self.top
#         self.top=self.top.next
#         return temp.data
#     def print(self):
#         temp=self.top
#         print("Stack Elements:")
#         while temp:
#             print(temp.data, end=" -> ")
#             temp=temp.next
#         print("None")
# class Queue:
#     def __init__(self):
#         self.front = None
#         self.rear = None
#     def is_empty(self):
#         return self.front is None
#     def enqueue(self, data):
#         new = Node(data)
#         if self.rear is None:
#             self.front = self.rear = new
#         else:
#             self.rear.next = new
#             self.rear = new
#     def dequeue(self):
#         if self.front:
#             temp=self.front
#             data=temp.data
#             self.front=self.front.next
#             if self.front is None:
#                 self.rear=None
#             return data
#         else:
#             return None
#     def print_queue(self):
#         curr=self.front
#         print("Queue Elements:")
#         while curr is not None:
#             print(curr.data, end=" -> ")
#             curr=curr.next
#         print("None")
# def reverse_stack(st1):
#     q1=Queue()
#     # Transfer Stack to Queue
#     while st1.top is not None:
#         q1.enqueue(st1.pop())
#     q1.print_queue()
#     # Transfer Queue back to Stack
#     while not q1.is_empty():
#         st1.push(Node(q1.dequeue()))
# # Main program
# st=Stack()
# st.push(Node(10))
# st.push(Node(20))
# st.push(Node(30))
# st.push(Node(40))
# print("Original Stack:")
# st.print()
# reverse_stack(st)
# print("\nReversed Stack:")
# st.print()


# def length_of_longest_substring(s: str) -> int:
#     last = {}
#     left = best = 0
#     for right, ch in enumerate(s):
#         if ch in last and last[ch] >= left:
#             left = last[ch] + 1
#         last[ch] = right
#         best = max(best, right - left + 1)
#     return best


# print(length_of_longest_substring("abcabcbb"))  # 3
# print(length_of_longest_substring("bbbbb"))     # 1
# print(length_of_longest_substring("pwwkew"))    # 3



# def frequency_array(arr):
#     freq = [0] * 101
#     for x in arr:
#         freq[x - 900] += 1
#     return freq


# res = frequency_array([901, 901, 902, 910])
# print(res[:12])  # [0, 2, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0]
# print(len(res))  # 101




# class Node:
#     def __init__(self,value):
#             self.left = None
#             self.data = value
#             self.right = None

# class BST:
    
#     def __init__(self):
#          self.root = None
#          self.count = 0
#     def insert(self,new_node):
#         if self.root is None:
#               self.root = new_node

#         else :
#              temp = self.root
#              while True:
#                 if new_node.data<temp.data:
#                     if temp.left is None:
#                         temp.left = new_node
#                         return
#                     else:
#                         temp = temp.left
#                 else:
#                     if temp.right is None:
#                         temp.right = new_node
#                         return
#                     else:
#                         temp = temp.right

#     def inorder(self,rt):
#          if rt is None:
#               return
#          else:
#               self.inorder(rt.left)
#               print(rt.data,end =" ")
#               self.inorder(rt.right)

#     def level_order(self,rt):
#         if rt is None:
#             print("bst is empty")
#             return
#         arr =[]
#         cnt = 0
#         arr.append(rt)
#         while(cnt<len(arr)):
#             temp = arr[cnt]
#             cnt +=1
#             print(temp.data,end=" ")
#             if temp.left:
#                 arr.append(temp.left)
#             if temp.right:
#                 arr.append(temp.right)

#     def countleaf(self,rt):
#         if rt is None:
#             return
#         else:
#             self.countleaf(rt.left)
#             if rt.left is None and rt.right is None:
#                 self.count += 1
#             print(rt.data,end =" ")
#             self.countleaf(rt.right)

#     def countnleaf(self,rt):
#         if rt is None:
#             return
#         else:
#             self.countnleaf(rt.left)
#             if rt.left is not None or rt.right is not None:
#                 self.count += 1
#             print(rt.data,end =" ")
#             self.countnleaf(rt.right)

#     def preorder(self,rt):
#          if rt is None:
#             return
#          else:
#             print(rt.data,end =" ")
#             self.preorder(rt.left)
#             self.preorder(rt.right)

#     def postorder(self,rt):
#          if rt is None:
#             return
#          else:
#             self.postorder(rt.left)
#             self.postorder(rt.right)
#             print(rt.data,end =" ")

#     def findminmax(self,rt):
#         if rt is None:
#             return
#         temp = rt
#         while temp.left:
#             temp = temp.left
#         print("\nMin : ",temp.data)
#         temp = rt
#         while temp.right:
#             temp = temp.right
#         print("\nMax : ",temp.data)

#     def deletenode(self, rt, val):
#         if rt is None:
#             return None

#         if val < rt.data:
#             rt.left = self.deletenode(rt.left, val)
#         elif val > rt.data:
#             rt.right = self.deletenode(rt.right, val)
#         else:
#             # Case 1 & 2: 0 or 1 child
#             if rt.left is None:
#                 return rt.right
#             if rt.right is None:
#                 return rt.left

#             # Case 3: 2 children -> replace with inorder successor
#             succ = self.get_successor(rt)
#             rt.data = succ.data
#             rt.right = self.deletenode(rt.right, succ.data)

#         return rt

#     def get_successor(self,temp):
#         temp = temp.right
#         while temp is not None and temp.left is not None:
#             temp = temp.left
#         return temp

#     def search(self,key):
#         temp = self.root
#         while temp:
#             if temp.data == key:
#                 return True
#             elif key<temp.data:
#                 temp = temp.left
#             else:
#                 temp = temp.right
#         return False


# b1= BST()
# b1.insert(Node(100))
# b1.insert(Node(10))
# b1.insert(Node(450))
# b1.insert(Node(4))
# b1.insert(Node(65))
# b1.insert(Node(300))
# b1.insert(Node(500))
# b1.insert(Node(50))
# print("Inorder : ")
# b1.inorder(b1.root)
# print("\nPreorder : ")
# b1.preorder(b1.root)
# print("\nPostorder : ")
# b1.postorder(b1.root)
# b1.findminmax(b1.root)
# print()
# b1.root = b1.deletenode(b1.root,4)
# print("\nInorder after delete : ")
# b1.inorder(b1.root)
# b1.root = b1.deletenode(b1.root,65)
# print("\nInorder after delete : ")
# b1.inorder(b1.root)
# b1.root = b1.deletenode(b1.root,450)
# print("\nInorder after delete : ")
# b1.inorder(b1.root)
# b1.search(50)
# b1.count = 0
# b1.countleaf(b1.root)
# print("\n total number of leaf nodes : ",b1.count)
# b1.count = 0
# b1.countnleaf(b1.root)
# print("\n total number of non leaf nodes : ",b1.count)
# if b1.search(50):
#     print("\nfound the node")
# else:
#     print("\nnot found")
# print("\nLevel order :")
# b1.level_order(b1.root)



# from collections import Counter


# def unique_occurrences(arr):
#     freq = Counter(arr).values()
#     return len(freq) == len(set(freq))


# print(unique_occurrences([1, 2, 2, 1, 1, 3]))  
# print(unique_occurrences([1, 2]))              



# def sum_of_unique(nums):
#     return sum(x for x, c in Counter(nums).items() if c == 1)


# print(sum_of_unique([1, 2, 3, 2]))     # 4
# print(sum_of_unique([1, 1, 1, 1, 1]))  # 0
# print(sum_of_unique([1, 2, 3, 4, 5]))  # 15



# def analyzeNumber(n: int) -> dict:
#     def is_prime(x):
#         if x < 2:
#             return False
#         if x % 2 == 0:
#             return x == 2
#         i = 3
#         while i * i <= x:
#             if x % i == 0:
#                 return False
#             i += 2
#         return True

#     return {
#         "is_even": n % 2 == 0,
#         "is_positive": n > 0,
#         "is_prime": is_prime(n),
#         "is_perfect_square": n >= 0 and int(n**0.5)**2 == n,
#         "digit_count": len(str(abs(n))),
#     }

# print(analyzeNumber(123))


# def is_leap_year(year):
#     return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


# print(is_leap_year(2020))  
# print(is_leap_year(1900))  
# print(is_leap_year(2000))  


# def subarray_sum(nums: list[int], k: int) -> int:
#     count = 0
#     prefix = 0
#     seen = {0: 1}  # prefix sum -> times seen (empty prefix counts once)
#     for x in nums:
#         prefix += x
#         count += seen.get(prefix - k, 0)
#         seen[prefix] = seen.get(prefix, 0) + 1
#     return count


# print(subarray_sum([1, 1, 1], 2))  # 2
# print(subarray_sum([1, 2, 3], 3))  # 2
# print(subarray_sum([1, -1, 0], 0)) # 3


# def product_except_self(nums: list[int]) -> list[int]:
#     n = len(nums)
#     ans = [1] * n

#     left = 1
#     for i in range(n):
#         ans[i] = left        # product of everything left of i
#         left *= nums[i]

#     right = 1
#     for i in range(n - 1, -1, -1):
#         ans[i] *= right      # multiply by product of everything right of i
#         right *= nums[i]

#     return ans




# from collections import defaultdict


# def group_anagrams(strs: list[str]) -> list[list[str]]:
#     groups = defaultdict(list)
#     for s in strs:
#         count = [0] * 26
#         for ch in s:
#             count[ord(ch) - ord("a")] += 1
#         groups[tuple(count)].append(s)
#     return list(groups.values())


# print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
# # [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
# print(group_anagrams([""]))   # [['']]
# print(group_anagrams(["a"]))  # [['a']]


# print(product_except_self([1, 2, 3, 4]))       # [24, 12, 8, 6]
# print(product_except_self([-1, 1, 0, -3, 3]))  # [0, 0, 9, 0, 0]

from unittest import result
import numpy as np

# arr = np.array([1, 2, 3, 4, 5])
# arr2 = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10],[2,0,3,32,0],[93,0,98,0,83]])


# print(arr)
# print(arr2)
# print(arr2.ndim)
# print(arr2.shape)
# print(arr2.dtype)
# print(arr2.size)
# print(arr2.mean(axis=0))
# print(arr2+5)
# print(arr2-5)
# print(np.zeros((3,3)))
# print(np.ones((3,3)))




# names = np.array(["Rahul", "Amit", "Priya", "Rohan", "Sneha"])
# marks = np.array([
#   [80, 90, 70, 85, 95],
#   [90, 80, 75, 85, 45],
#   [85, 80, 70, 85, 35],
#   [95, 80, 70, 85, 45],
#   [80, 80, 70, 85, 25],
# ]
# )


# avg = marks.mean(axis=0)
# print("Average Marks:", avg)
# marks_max = marks.max()
# print("Max Marks:", marks_max)
# student_avg = marks.mean(axis=1)
# print("Student Average Marks:", student_avg)



# sales = np.array([
#     [1000, 2000, 1500, 2500, 3000, 3500],
#     [2500, 3000, 2000, 2800, 3200, 4000],
#     [1800, 2200, 2800, 3000, 3500, 3800],
#     [3000, 3500, 4000, 4200, 4500, 5000],
#     [1500, 1800, 2000, 2300, 2700, 3000]
# ])

# products = np.array([
#     ["Laptop", "Mouse", "Keyboard", "Monitor", "Speaker", "Headphones"]
# ])

# print("Sales Data:")
# print(sales)

# total_sales = sales.sum(axis=0)
# print("\nTotal Sales:", total_sales)

# average_sales = sales.mean(axis=1)
# print("Average Sales:", average_sales)

# highest_sale = sales.max(axis=0)
# print("Highest Sale:", highest_sale)

# lowest_sale = sales.min(axis=0)
# print("Lowest Sale:", lowest_sale)

# print("Best Selling Product:", products[0][np.argmax(total_sales)])




# patients = np.array([
#     ["Rahul", "Amit", "Priya", "Sneha", "Rohan",
#      "Neha", "Karan", "Anjali", "Vikram", "Pooja"]
# ])

# heart_rate = np.array([
#     [72, 75, 78, 74, 76],
#     [85, 88, 90, 86, 84],
#     [90, 92, 95, 91, 93],
#     [68, 70, 72, 69, 71],
#     [105, 108, 110, 106, 104],
# ])

# print("Patient Heart Rate Data:")
# print(heart_rate)

# average = heart_rate.mean(axis=1)
# print("\nAverage Heart Rate of Each Patient:")
# print(average)

# highest = heart_rate.max(axis=1)
# print("\nHighest Heart Rate of Each Patient:")
# print(highest)

# total = heart_rate.sum(axis=0)
# print("\nTotal Heart Rate Each Day:")
# print(total)

# print(heart_rate>80)


# lowest = heart_rate.min(axis=1)
# print("\nLowest Heart Rate of Each Patient:")
# print(lowest)


# print("\nPatient with Highest Average Heart Rate:")
# print(patients[0][np.argmax(average)])






# consumption = np.array([
#     [120.5, 135.8, 140.2, 150.6, 160.4, 155.9],
#     [200.5, 210.2, 190.8, 220.4, 230.6, 225.3],
#     [150.2, 160.5, 170.8, 165.4, 180.6, 175.2],
#     [90.5, 100.8, 110.3, 105.6, 115.2, 120.7],
# ])

# print("Electricity Consumption:")
# print(consumption)

# total = consumption.sum(axis=1)
# print("\nTotal Consumption:", total)

# average = consumption.mean(axis=1)
# print("\nAverage Consumption:", average)

# highest = consumption.max(axis=1)
# print("\nHighest Consumption:", highest)

# lowest = consumption.min(axis=1)
# print("\nLowest Consumption:", lowest)

# monthly_total = consumption.sum(axis=0)
# print("\nMonthly Total Consumption:", monthly_total)

# import pandas as pd

# data = {
#   "Python": [72, 75, 78, 74, 76],
#   "DSA": [85, 88, 90, 86, 84],
#   "ADBMS": [90, 92, 95, 91, 93],
#   "NT": [68, 70, 72, 69, 71],
# }

# df = pd.DataFrame(data)
# print(df)
# print(df.shape)
# print(df.columns)
# print(df.index)
# print(df.size)
# print(df.dtypes)

# marks = pd.Series(
#   [72, 75, 78, 74, 76],
#   index=["Neha","Rakesh","Gaurav","Pranit","Dhruv"]  
# )

# print(marks)
# print(marks["Neha"])
# print(marks.mean())
# print(marks.max())
# print(marks.min())
# print(marks.sum())




# import pandas as pd

# # =================================
# # 1. READ CSV FILE
# # =================================

# df = pd.read_csv("sales.csv")

# print("\n----- ORIGINAL DATA -----")
# print(df)


# # =================================
# # 2. DISPLAY DATA
# # =================================

# print("\n----- HEAD -----")
# print(df.head())

# print("\n----- FIRST 10 ROWS -----")
# print(df.head(10))

# print("\n----- TAIL -----")
# print(df.tail())

# print("\n----- RANDOM 5 ROWS -----")
# print(df.sample(5))


# # =================================
# # 3. DATA INFORMATION
# # =================================

# print("\n----- SHAPE -----")
# print(df.shape)

# print("\n----- SIZE -----")
# print(df.size)

# print("\n----- COLUMNS -----")
# print(df.columns)

# print("\n----- DATA TYPES -----")
# print(df.dtypes)

# print("\n----- INFO -----")
# df.info()

# print("\n----- DESCRIBE -----")
# print(df.describe())


# # =================================
# # 4. UNIQUE AND COUNT FUNCTIONS
# # =================================

# print("\n----- UNIQUE CATEGORY -----")
# print(df["Category"].unique())

# print("\n----- UNIQUE COUNT -----")
# print(df["Category"].nunique())

# print("\n----- VALUE COUNTS -----")
# print(df["Category"].value_counts())

# print("\n----- PRODUCT COUNTS -----")
# print(df["Product"].value_counts())

# print("\n----- NON NULL COUNT -----")
# print(df.count())


# # =================================
# # 5. STATISTICAL FUNCTIONS
# # =================================

# print("\n----- SUM -----")
# print(df["Price"].sum())

# print("\n----- MEAN -----")
# print(df["Price"].mean())

# print("\n----- MEDIAN -----")
# print(df["Price"].median())

# print("\n----- MODE -----")
# print(df["Price"].mode())

# print("\n----- MAXIMUM -----")
# print(df["Price"].max())

# print("\n----- MINIMUM -----")
# print(df["Price"].min())

# print("\n----- STANDARD DEVIATION -----")
# print(df["Price"].std())

# print("\n----- VARIANCE -----")
# print(df["Price"].var())


# # =================================
# # 6. FILTERING
# # =================================

# print("\n----- PRICE GREATER THAN 5000 -----")
# print(df[df["Price"] > 5000])

# print("\n----- PRICE LESS THAN 1000 -----")
# print(df[df["Price"] < 1000])

# print("\n----- ELECTRONICS PRODUCTS -----")
# print(df[df["Category"] == "Electronics"])

# print("\n----- MULTIPLE CONDITIONS -----")
# print(df[(df["Price"] > 1000) & (df["Qty"] > 2)])

# print("\n----- ISIN -----")
# print(df[df["Category"].isin(["Electronics", "Furniture"])])

# print("\n----- BETWEEN -----")
# print(df[df["Price"].between(500, 5000)])


# # =================================
# # 7. SORTING
# # =================================

# print("\n----- ASCENDING ORDER -----")
# print(df.sort_values("Price"))

# print("\n----- DESCENDING ORDER -----")
# print(df.sort_values("Price", ascending=False))

# print("\n----- TOP 5 EXPENSIVE PRODUCTS -----")
# print(df.nlargest(5, "Price"))

# print("\n----- TOP 5 CHEAPEST PRODUCTS -----")
# print(df.nsmallest(5, "Price"))


# # =================================
# # 8. MISSING VALUES
# # =================================

# print("\n----- NULL VALUES -----")
# print(df.isnull().sum())

# print("\n----- NOT NULL -----")
# print(df.notnull().sum())

# print("\n----- ANY NULL -----")
# print(df.isnull().values.any())


# # =================================
# # 9. DUPLICATE VALUES
# # =================================

# print("\n----- DUPLICATES -----")
# print(df.duplicated().sum())

# print("\n----- REMOVE DUPLICATES -----")
# df = df.drop_duplicates()


# # =================================
# # 10. COLUMN OPERATIONS
# # =================================

# print("\n----- SELECT ONE COLUMN -----")
# print(df["Product"])

# print("\n----- SELECT MULTIPLE COLUMNS -----")
# print(df[["Product", "Category", "Price"]])

# # Create new column
# df["Total_Sales"] = df["Qty"] * df["Price"]

# print("\n----- TOTAL SALES -----")
# print(df[["Product", "Qty", "Price", "Total_Sales"]])

# # Rename column
# df = df.rename(columns={"Qty": "Quantity"})

# print("\n----- RENAMED COLUMNS -----")
# print(df.columns)


# # =================================
# # 11. GROUP BY
# # =================================

# print("\n----- CATEGORY WISE SALES -----")
# print(df.groupby("Category")["Total_Sales"].sum())

# print("\n----- CATEGORY WISE QUANTITY -----")
# print(df.groupby("Category")["Quantity"].sum())

# print("\n----- CATEGORY WISE AVERAGE PRICE -----")
# print(df.groupby("Category")["Price"].mean())

# print("\n----- MULTIPLE AGGREGATIONS -----")
# print(df.groupby("Category")["Price"].agg(
#     ["sum", "mean", "min", "max", "count"]
# ))


# # =================================
# # 12. STRING FUNCTIONS
# # =================================

# print("\n----- UPPERCASE -----")
# print(df["Category"].str.upper())

# print("\n----- LOWERCASE -----")
# print(df["Category"].str.lower())

# print("\n----- STRING LENGTH -----")
# print(df["Product"].str.len())

# print("\n----- CONTAINS LAPTOP -----")
# print(df[df["Product"].str.contains("Laptop", case=False)])




# print("\n----- DIFFERENT AGG PER COLUMN -----")
# print(df.groupby("Category").agg({
#     "Quantity": "sum",
#     "Price": "mean",
#     "Total_Sales": ["sum", "max"]
# }))

# print("\n----- NAMED AGGREGATION -----")
# print(df.groupby("Category").agg(
#     Orders=("Order_ID", "count"),
#     Total_Qty=("Quantity", "sum"),
#     Avg_Price=("Price", "mean"),
#     Revenue=("Total_Sales", "sum"),
#     Max_Sale=("Total_Sales", "max")
# ))

# # print("\n----- CUSTOM AGG (RANGE) -----")
# # print(df.groupby("Category")["Price"].agg(lambda x: x.max() - x.min()))

# # print("\n----- FIRST / LAST / MEDIAN / STD -----")
# # print(df.groupby("Category")["Price"].agg(["first", "last", "median", "std"]))

# # print("\n----- AGG ON WHOLE COLUMN -----")
# # print(df["Total_Sales"].agg(["sum", "mean", "min", "max", "count"]))

# # print("\n----- AGG ON MULTIPLE COLUMNS -----")
# # print(df[["Quantity", "Price", "Total_Sales"]].agg(["sum", "mean", "max"]))

# # print("\n----- TRANSFORM (REVENUE SHARE %) -----")
# # df["Revenue_Share"] = (
# #     df["Total_Sales"] / df.groupby("Category")["Total_Sales"].transform("sum") * 100
# # ).round(2)
# # print(df[["Product", "Category", "Revenue_Share"]])

# # print("\n----- PIVOT TABLE -----")
# # print(df.pivot_table(
# #     index="Category",
# #     values=["Quantity", "Total_Sales"],
# #     aggfunc={"Quantity": "sum", "Total_Sales": ["sum", "mean"]}
# # ))

# # print("\n----- CUMULATIVE SUM -----")
# # df["Cumulative_Sales"] = df["Total_Sales"].cumsum()
# # print(df[["Order_ID", "Total_Sales", "Cumulative_Sales"]])

# print("\n========== OVERALL SUMMARY ==========")

# total_rev = df["Total_Sales"].sum()
# top = df.loc[df["Total_Sales"].idxmax()]
# low = df.loc[df["Total_Sales"].idxmin()]

# print("Total Revenue    :", total_rev)
# print("Total Orders     :", len(df))
# print("Total Units Sold :", df["Quantity"].sum())
# print("Avg Order Value  :", round(df["Total_Sales"].mean(), 2))
# print("Highest Order    :", top["Product"], "-", top["Total_Sales"])
# print("Lowest Order     :", low["Product"], "-", low["Total_Sales"])

# summary = df.groupby("Category").agg(
#     Orders=("Order_ID", "count"),
#     Units=("Quantity", "sum"),
#     Revenue=("Total_Sales", "sum")
# )
# summary["Share_%"] = (summary["Revenue"] / total_rev * 100).round(2)

# print("\nCategory Summary:")
# print(summary.sort_values("Revenue", ascending=False))
# print("\nTop Category:", summary["Revenue"].idxmax())





# rev = df.groupby("Category")["Total_Sales"].sum().sort_values(ascending=False)

# ax = rev.plot(kind="bar", color="steelblue", figsize=(8, 5))
# ax.set_title("Revenue by Category")
# ax.set_ylabel("Revenue")
# ax.tick_params(axis="x", rotation=0)
# for i, v in enumerate(rev):
#     ax.text(i, v, f"{v:,}", ha="center", va="bottom")

# plt.tight_layout()
# plt.show()

# import matplotlib.pyplot as plt
# #student Names
# students = np.array(["Charu","Bharat","Swara","Ashish","Gaurav"])
# #marks

# marks=np.array([    [78,85,53,95],  
#                     [89,78,89,25],   
#                     [67,45,62,46],   
#                     [56,58,71,63],   
#                     [86,69,76,89] 
#                ])

# subjects = ["Python","DSA","ADBMS","NT"]
# print(marks)
# print(subjects)

# #calculate sub wise average
# sub_avg = marks.mean(axis = 0)

# #calculate student wise avg
# std_avg = marks.mean(axis = 1)

# print("sub wise avg:",sub_avg)
# print("stud wise avg:",std_avg)


# plt.plot(
#   subjects,
#   sub_avg,
#   color="red",
#   marker="D",
#   linestyle="-",
#   linewidth=2,
#   markersize=8
# )
# plt.title("Subject Wise Average")
# plt.xlabel("Subjects")
# plt.ylabel("Average Marks")

# plt.ylim(0,100)
# plt.grid(True)
# plt.show()


# plt.bar(
#   students,
#   std_avg,
#   color=["blue","green","orange","red","yellow"]

# )

# plt.title("Student Wise Average")
# plt.xlabel("Students")
# plt.ylabel("Average Marks")

# plt.ylim(0,100)
# plt.grid(axis="y")

# plt.show()


# plt.plot(subjects,marks[0],marker="o",label="Charu")
# plt.plot(subjects,marks[1],marker="s",label="Bharat")
# plt.plot(subjects,marks[2],marker="^",label="Swara")
# plt.plot(subjects,marks[3],marker="d",label="Ashish")
# plt.plot(subjects,marks[4],marker="B",label="Gaurav")



# plt.title("Subject Wise Student Performance")
# plt.xlabel("Subjects")
# plt.ylabel("Marks")
# plt.legend()
# plt.grid(True)
# plt.ylim(0,100)


# plt.show()

# df = pd.read_csv("sales.csv").rename(columns={"Quantity": "Qty"})
# df["Total_Sales"] = df["Qty"] * df["Price"]
# rev = df.groupby("Category")["Total_Sales"].sum().sort_values(ascending=False)

# plt.bar(rev.index, rev.values, color=["blue", "green", "orange", "red"])
# plt.title("Revenue by Category")
# plt.xlabel("Category")
# plt.ylabel("Revenue")
# plt.grid(axis="y")
# for i, v in enumerate(rev.values):
#     plt.text(i, v, f"{v:,}", ha="center", va="bottom")
# plt.show()


# plt.pie(
#     rev.values,
#     labels=rev.index,
#     autopct="%1.1f%%",
#     colors=["blue", "green", "orange", "red"],
#     startangle=90
# )
# plt.title("Category wise quantity sold")
# plt.show()

# plt.hist(df["Price"], bins=6, color="steelblue", edgecolor="green")
# plt.title("Product Price Distribution")
# plt.xlabel("Price")
# plt.ylabel("Number of Products")
# plt.grid(axis="y")
# plt.show()



# plt.figure()
# plt.scatter(df["Qty"], df["Total_Sales"], color="purple", s=80, edgecolor="black")
# for _, r in df.iterrows():
#     plt.annotate(r["Product"], (r["Qty"], r["Total_Sales"]), fontsize=8,
#                  xytext=(4, 4), textcoords="offset points")
# plt.title("Quantity vs Revenue")
# plt.xlabel("Quantity Sold")
# plt.ylabel("Revenue")
# plt.grid(True)
# plt.show()

# plt.figure(figsize=(12, 5))
# plt.plot(
#     df["Order_ID"],
#     df["Total_Sales"],
#     color="orange",
#     marker="o",
#     linestyle="-",
#     linewidth=2,
#     markersize=6
# )
# plt.title("Revenue by Order")
# plt.xlabel("Order ID")
# plt.ylabel("Revenue")
# plt.xticks(rotation=45)
# plt.grid(True)
# plt.tight_layout()
# plt.show()

# plt.plot(
#   df["OrderID"],
#   df["Revenue"],
#   color="orange",
#   marker="*"
# )
# plt.title("Revenue")

# plt.scatter(
#   df["Qunatity"],
#   df["Revenue"],
#   color="green"
#   s=80
# )
# plt.title("Quantity vs Revenue")
# plt.xlabel("Quantity")
# plt.ylabel("Revenue")
# plt.grid(True)
# plt.show()



# Sales analysis - run cell by cell in VS Code (click "Run Cell" above each # %%)
# Needs: sales.csv in the same folder.  pip install pandas matplotlib

# %% 1. Imports and load data

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# tips=sns.load_dataset("tips")
# print(tips)
# total_bill = tips["total_bill"].to_numpy()
# tip_np=tips["tip"].to_numpy()
# print("Numpy Array - tot_bill:\n",total_bill[:10])
# print("Numpy Array - tip:\n",tip_np[:10])

# missing_total_bill = tips["total_bill"].isna().sum()
# missing_tip=tips["tip"].isna().sum()

# print("Missing Total Bill:\n",missing_total_bill)
# print("Missing Total Tip:\n",missing_tip)



# median_tip=tips["tip"].median()
# tips["tip"] = tips["tip"].fillna(median_tip)

# print("Median Tip",median_tip)
# print("Missing tip value after filling",tips["tip"].isna().sum())

# tips["tip_percent"] = (tips["tip"]/tips["total_bill"])*100
# tips["tip_rank"] = (tips["tip_percent"].rank(ascending=False))

# print("\n Top 5 Ranked customers by tip percnetage")
# print(tips[["total_bill","tip","tip_percent","tip_rank"]].head())

# plt.figure(figsize=(8,6))
# plt.scatter(tips["total_bill"],tips["tip"])
# plt.xlabel("Total Bill ($)")
# plt.ylabel("Tip ($)")
# plt.title("Scatter Plot: Total Bill vs Tip")
# plt.grid(True)
# plt.show()


# df = sns.load_dataset("car_crashes")
# print(df)

# total_arr=df["total"].to_numpy()
# print(total_arr)



# alcohol=pd.Series(df["alcohol"],name="alcohol")
# print(alcohol)

# print(df.isnull().sum())
# df["not_distracted"] = df["not_distracted"].fillna(df["not_distracted"].mean())

# print("Sum: ",df["not_distracted"].isnull().sum())

# high_speed= df[df["speeding"]>df["speeding"].mean()]
# print(high_speed)


# plt.figure(figsize=(8, 6))
# plt.scatter(df["alcohol"],df["speeding"],color="orange", edgecolors="black")
# plt.xlabel("Alcohol-related crashes")
# plt.ylabel("Speeding-related crashes")
# plt.title("Alcohol vs Speeding")
# plt.grid(True)
# plt.show()



# import re 

# text = "Contact number is 234567876 aa aaa aaa aaaaaa aaaaa bbbb babb ab bbb abbbb PYTHON122 Java456 C++ === 2025-10-11"

# result = re.findall(r"\d",text)

# print(result)
# print(re.findall("Contact",text))
# print(re.findall("is",text)
# )
# print(re.findall(r"a*",text))
# print(re.findall(r"a+",text))
# print(re.findall(r"a?",text))
# print(re.findall(r"b?",text))

# print(re.findall(r"[A-Z]",text))
# print(re.findall(r"[0-9]",text))
# print(re.findall(r"[A-Za-z]+",text))

# print(re.findall(r"PYTHON|Java",text))
# pattern = r"(\d{4})-(\d{2})-(\d{2})"
# result = re.search(pattern,text)

# if result:
#   print(result.group(0))
#   print(result.group(1))
#   print(result.group(2))
#   print(result.group(3))


# n_text = "cat category scatter cat"
# print(re.findall(r"\bcat\b",n_text))

# html = "<p>Hello</p><p>World</p>"
# print(re.findall(r"<.*>",html))
# print(re.findall(r"<.*?>",html))


# caps = "Python PYTHON python"
# print(re.findall(r"python",text,re.IGNORECASE))

# print(re.search(r"scatter",n_text))

# print(re.findall(r"scatter",n_text))

# print(re.sub(r"scatter","catter",n_text))

# print(re.split(r"\s",n_text))


# currency = "100 USD , 200 AED , 300 INR"

# print(re.findall(r"\d+(?= USD)",currency))

# print(re.findall(r"\d+(?! USD)",currency))

# print(re.findall(r"\d+(?! USD)",currency))





# df = pd.read_csv("sales.csv", parse_dates=["date"])
# print(df)

# # %% 2. Column operations
# df["Revenue"] = df["quantity"] * df["unit_price"]   # same as total_revenue

# df["price_category"] = df["unit_price"].apply(
#     lambda x: "premium" if x > 100
#     else "medium" if x >= 30
#     else "budget"
# )

# disc_rates = {
#     "Electronics": 0.10,
#     "Furniture": 0.15,
#     "Office Supplies": 0.15,
#     "Beverages": 0.05,
# }
# df["Discount_Rate"] = df["category"].map(disc_rates)
# df["final_price"] = df["unit_price"] * (1 - df["Discount_Rate"])

# print(df[["product", "category", "unit_price", "price_category",
#           "Discount_Rate", "final_price"]])

# # %% 3. Category report and overall summary
# category_report = df.groupby("category").agg(
#     total_ord=("order_id", "count"),
#     total_qty=("quantity", "sum"),
#     total_rev=("Revenue", "sum"),
#     avg_order_revenue=("Revenue", "mean"),
#     avg_unit_price=("unit_price", "mean"),
# )
# print(category_report.round(2))

# print("\nTotal revenue          :", round(df["Revenue"].sum(), 2))
# print("Total quantity sold    :", df["quantity"].sum())
# print("Average revenue/order  :", round(df["Revenue"].mean(), 2))
# print("Highest order revenue  :", df["Revenue"].max())
# print("Lowest order revenue   :", df["Revenue"].min())
# print("Total orders           :", len(df))

# # %% 4. Bar chart - revenue by category
# cat_revenue = df.groupby("category")["Revenue"].sum().sort_values(ascending=False)

# plt.figure(figsize=(8, 5))
# plt.bar(cat_revenue.index, cat_revenue.values,
#         color="skyblue", edgecolor="black")
# for i, v in enumerate(cat_revenue.values):
#     plt.text(i, v, f"{v:,.2f}", ha="center", va="bottom")
# plt.title("Category wise revenue")
# plt.xlabel("Category")
# plt.ylabel("Revenue")
# plt.xticks(rotation=30)
# plt.grid(axis="y")
# plt.tight_layout()
# plt.show()

# # %% 5. Pie chart - quantity sold by category
# cat_qty = df.groupby("category")["quantity"].sum()

# plt.figure(figsize=(6, 6))
# plt.pie(cat_qty, labels=cat_qty.index, autopct="%1.1f%%", startangle=90)
# plt.title("Category wise quantity sold")
# plt.show()

# # %% 6. Histogram - unit price distribution
# plt.figure(figsize=(8, 5))
# plt.hist(df["unit_price"], bins=6, color="orange", edgecolor="red")
# plt.title("Distribution of product price")
# plt.xlabel("Unit price")
# plt.ylabel("No. of products")
# plt.grid(axis="y")
# plt.show()

# # %% 7. Scatter plot - quantity vs revenue
# plt.figure(figsize=(8, 5))
# plt.scatter(df["quantity"], df["Revenue"], color="purple", s=80, edgecolor="black")
# for _, r in df.iterrows():
#     plt.annotate(r["product"], (r["quantity"], r["Revenue"]), fontsize=8,
#                  xytext=(4, 4), textcoords="offset points")
# plt.title("Quantity vs Revenue")
# plt.xlabel("Quantity")
# plt.ylabel("Revenue")
# plt.grid(True)
# plt.show()

# # %% 8. Line plot - revenue by order
# plt.figure(figsize=(10, 5))
# plt.plot(df["order_id"], df["Revenue"], color="orange", marker="*", markersize=10)
# plt.title("Revenue across orders")
# plt.xlabel("Order ID")
# plt.ylabel("Revenue")
# plt.xticks(rotation=45)
# plt.grid(True)
# plt.tight_layout()
# plt.show()


# =================================
# 13. APPLY AND MAP
# =================================

# print("\n----- APPLY -----")
# df["Double_Price"] = df["Price"].apply(lambda x: x * 2)
# print(df["Double_Price"])

# print("\n----- MAP -----")
# df["Category_Code"] = df["Category"].map({
#     "Electronics": 1,
#     "Accessories": 2,
#     "Furniture": 3,
#     "Stationery": 4
# })
# print(df[["Category", "Category_Code"]])


# # =================================
# # 14. INDEX FUNCTIONS
# # =================================

# print("\n----- INDEX -----")
# print(df.index)

# print("\n----- ILOC -----")
# print(df.iloc[0])

# print("\n----- LOC -----")
# print(df.loc[0])

# print("\n----- RESET INDEX -----")
# df = df.reset_index(drop=True)


# # =================================
# # 15. FINAL SALES REPORT
# # =================================

# print("\n========== SALES REPORT ==========")

# print("Total Orders:", len(df))

# print("Total Quantity:", df["Quantity"].sum())

# print("Total Revenue:", df["Total_Sales"].sum())

# print("Average Price:", df["Price"].mean())

# print("\nCategory Wise Revenue:")
# print(df.groupby("Category")["Total_Sales"].sum())

# print("\nTop 5 Products by Sales:")
# print(df.nlargest(5, "Total_Sales")[
#     ["Product", "Total_Sales"]
# ])


# # =================================
# # 16. EXPORT CSV FILES
# # =================================

# df.to_csv("Updated_Sales.csv", index=False)

# df[df["Category"] == "Electronics"].to_csv(
#     "Electronics_Sales.csv", index=False
# )

# print("\nCSV FILES CREATED SUCCESSFULLY!")



# from collections import Counter


# def top_k_frequent(nums: list[int], k: int) -> list[int]:
#     count = Counter(nums)
#     buckets = [[] for _ in range(len(nums) + 1)]  # index = frequency
#     for num, freq in count.items():
#         buckets[freq].append(num)

#     res = []
#     for freq in range(len(buckets) - 1, 0, -1):
#         for num in buckets[freq]:
#             res.append(num)
#             if len(res) == k:
#                 return res


# print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))  # [1, 2]
# print(top_k_frequent([1], 1))                 # [1]








# def longest_consecutive(nums: list[int]) -> int:
#     s = set(nums)
#     best = 0
#     for x in s:
#         if x - 1 not in s:          # x is the start of a sequence
#             length = 1
#             while x + length in s:
#                 length += 1
#             best = max(best, length)
#     return best


# print(longest_consecutive([100, 4, 200, 1, 3, 2]))            # 4
# print(longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]))    # 9
# print(longest_consecutive([]))                                # 0





# def merge(left,right):
#   result = []
#   i =j=0
#   while i < len(left) and j <len(right):
#     if left[i] <= right[j]:
#       result.append(left[i])
#       i +=1
#     else:
#       result.append(right[j])
#       j+=1
#   result.extend(left[i:])
#   result.extend(right[j:])
#   return result 
# def merge_sort(arr):
#   if len(arr)<=1:
#     return arr
#   mid = len(arr)//2
#   left = merge_sort(arr[:mid])
#   right = merge_sort(arr[mid:])
#   return merge(left,right)

# print(merge_sort([38, 27, 43, 3, 9, 82, 10]))





# partitions = 0
# comparisons = 0

# def merge_sort(arr):
#     global partitions, comparisons

#     if len(arr) <= 1:
#         return arr

#     mid = len(arr) // 2
#     partitions += 1                  
#     left = merge_sort(arr[:mid])
#     right = merge_sort(arr[mid:])

#     result = []
#     i = 0
#     j = 0
#     while i < len(left) and j < len(right):
#         comparisons += 1            
#         if left[i] <= right[j]:
#             result.append(left[i])
#             i += 1
#         else:
#             result.append(right[j])
#             j += 1

#     return result + left[i:] + right[j:]

# data = [28, 17, 44, 5, 10, 81, 11]

# print("Unsorted Array:", data)
# print("Merge Sort:", merge_sort(data))
# print("No. of partitions:", partitions)
# print("No. of comparisons:", comparisons)




# partitions = 0
# swaps = 0

# def quick_sort(arr, low, high):
#     global partitions, swaps

#     if low < high:
#         partitions += 1            
#         pivot = arr[high]
#         i = low

#         for j in range(low, high):
#             if arr[j] < pivot:
#                 arr[i], arr[j] = arr[j], arr[i]
#                 swaps += 1
#                 i += 1

#         arr[i], arr[high] = arr[high], arr[i]
#         swaps += 1                   

#         quick_sort(arr, low, i - 1)
#         quick_sort(arr, i + 1, high)

# # arr = list(map(int, input("Enter elements separated by space: ").split()))
# arr = data
# print("Unsorted Array:", arr)
# quick_sort(arr, 0, len(arr) - 1)
# print("Quick Sort:", arr)
# print("No. of partitions:", partitions)
# print("No. of swaps:", swaps)





# def bubble_sort(arr):
#     n = len(arr)
#     for i in range(n - 1):
#         for j in range(n - 1 - i):
#             if arr[j] > arr[j + 1]:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]

# def binary_search(arr, key):
#     low, high = 0, len(arr) - 1
#     while low <= high:
#         mid = (low + high) // 2
#         if arr[mid] == key:
#             return True
#         elif arr[mid] < key:
#             low = mid + 1
#         else:
#             high = mid - 1
#     return False

# arr = list(map(int, input("Enter elements separated by space: ").split()))

# print("Unsorted Array:", arr)
# bubble_sort(arr)
# print("Bubble Sort:", arr)

# key = int(input("Enter element to search: "))

# if binary_search(arr, key):
#     print("Found")
# else:
#     print("Not found")


# books = []
# for i in range(5):
#   id = int(input("ID: "))
#   title = input("Tittle: ")
#   books.append({"id":id,"title":title})



# def bubble_sort(books):
#   for i in range(len(books)-1):
#     for j in range(len(books)-1-i):
#       if books[j]["id"] > books[j+1]["id"]:
#         books[j] , books[j+1] = books[j+1] , books[j]

# def binary_search(books, key):
#   low = 0
#   high = len(books)-1
#   while(low<=high):
#     mid=(low+high)//2
#     if books[mid]["id"] == key:
#       return books[mid]
#     elif books[mid]["id"] < key:
#       low = mid+1
#     else:
#       high = mid -1

#   return None


# bubble_sort(books)
# print(books)

# found = binary_search(books,4)
# if found:
#   print("Found", found["title"])
# else:
#   print("Not Found")




# arr= []
# for i in range(5):
#   roll= int(input("ROLL: "))
#   name = input("Name: ")
#   marks = int(input("Marks: "))
#   arr.append({"roll":roll,"name":name,"marks":marks})

# partitions = 0
# comparisons= 0
# def merge_sort(arr):
#   global partitions,comparisons
#   if len(arr)<=1:
#     return arr
#   mid = len(arr)//2
#   partitions+=1
#   left = merge_sort(arr[:mid])
#   right = merge_sort(arr[mid:])
#   result = []
#   i = j= 0
#   while i <len(left) and j <len(right):
#     comparisons+=1
#     if left[i]["marks"] <= right[j]["marks"]:
#       result.append(left[i])
#       i+=1
#     else:
#       result.append(right[j])
#       j+=1
#   return result + left[i:] + right[j:]

# def binary_search(arr,key):
#   low = 0
#   high = len(arr)-1
#   while low<= high:
#     mid = (low+high) //2
#     if arr[mid]["roll"] == key:
#       return arr[mid]
#     elif arr[mid]["roll"] < key:
#       low = mid + 1
#     else:
#       high = mid-1
#   return None


# merge_sort(arr)
# print(arr)
# found = binary_search(arr,3)

# if found:
#   print("Found", found["roll"])
# else:
#   print("Not Found")



import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

crashes = sns.load_dataset("car_crashes")
print(crashes.head())


arr = crashes["total"].to_numpy()
print(arr)


alcohol = pd.Series(crashes["alcohol"])
print(alcohol.head(10))



print(crashes.isnull().sum())

median=crashes["not_distracted"].median()
crashes["not_distracted"] = crashes["not_distracted"].fillna(median)
print(crashes["not_distracted"].head(10))


speeding = crashes["speeding"].median()
print(crashes[crashes["speeding"]>speeding])

import numpy as np
import matplotlib.pyplot as plt

# Q1. Store marks and find subject and student averages. (2 M)
students = np.array(["Charu", "Bharat", "Swara", "Ashish", "Rohan"])
subjects = ["Python", "DSA", "ADBMS", "NT"]
marks = np.array([
    [78, 85, 94, 82],
    [89, 40, 96, 79],
    [63, 35, 68, 69],
    [56, 58, 28, 63],
    [86, 69, 76, 89]
])
sub_avg = marks.mean(axis=0)
stu_avg = marks.mean(axis=1)
print(sub_avg)
print(stu_avg)

# Q2. Line graph of subject-wise average. (5 M)
plt.plot(subjects, sub_avg, color="red", marker="o", linestyle="-", linewidth=2, markersize=8)
plt.title("Subject wise Average")
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(True)
plt.show()

# Q3. Bar graph of student-wise average. (5 M)
plt.bar(students, stu_avg, color=["blue", "green", "orange", "purple", "red"])
plt.title("Student wise Average")
plt.xlabel("Student")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.show()

# Q4. One line for each student. (5 M)
for i in range(len(students)):
    plt.plot(subjects, marks[i], marker="o", label=students[i])
plt.title("Subject wise Student Performance")
plt.xlabel("Subject")
plt.ylabel("Marks")
plt.ylim(0, 100)
plt.legend()
plt.grid(True)
plt.show()

# Q5. Scatter plot of study hours vs marks, and histogram of all marks. (8 M)
study_hrs = np.array([1, 2, 3, 4, 5, 6, 7])
hrs_marks = np.array([40, 78, 56, 85, 60, 96, 74])
plt.scatter(study_hrs, hrs_marks, color="green", s=80)
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.grid(True)
plt.show()

all_marks = marks.flatten()          # 2D to 1D
plt.hist(all_marks, bins=5, color="skyblue", edgecolor="black")
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()