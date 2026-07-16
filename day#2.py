## to check for palindrome 
number = int(input("Enter a number"))
original = number
reverse = 0 

while number > 0:
  digit = number % 10
  reverse = reverse * 10 + digit 
  number = number // 10

if original == reverse:
  print("number is palindrome")
else:
  print("Number is not palindrome")

## factorial 

number = int(input("Enter a number"))
original = number
fact = 1 

while number > 0:
  fact = fact * number 
  number = number - 1

print(original, "! = ", fact) 
  
