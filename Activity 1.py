#using try and except 
try:
 a = int(input("Enter your age: "))
 if a%2==0:
  print("Your age is even")
 else:
  print("Your age is odd")

except:
 print("No exception  occured")
