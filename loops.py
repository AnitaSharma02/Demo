numbers=[1,2,3,4,5,-6,-7,-8,-9]
positive_numbers=0
for i in numbers:
    if(i>0 ):
        print(i)
        positive_numbers+=1
print("Total positive numbers are: ", positive_numbers)
#----------------------------------------------
num =int (input("Enter a number: "))
sum_even=0
for i in range(1,num+1):
    if(i%2==0):
        sum_even+=i
print("Sum of even numbers is: ", sum_even)
#----------------------------------------------
n=int(input("Enter a number: "))

for i in range(1,11):
    if(i==5):
        continue   # this will continue the loop skipping the value 5, the next statement will not be executed
    print(n, 'x', i, '=', n*i)

#----------------------------------------------
val=(input("Enter a number: "))
reversed_str=''
for i in val:
    reversed_str=i+reversed_str
print("The reversed string is: ", reversed_str)
#----------------------------------------------

a= (input("Enter first number: "))
for char in a:
    if a.count(char)==1:
        print(char)

#----------------------------------------------
number=5
factorial=1
for i in range(1,number+1):
    factorial=factorial*i   
print("The factorial is: ", factorial)
#---using while loop-------------------------------------------
while number>0:
    factorial=factorial*number
    number=number-1
print("The factorial is: ", factorial)
#----------------------------------------------

while True:
    n=int(input("Enter a number b/w 1 to 10 : "))
    if 1< n<=10:
        print("You entered: ", n)
        break
    else:
        print("Try again")
#---------------prime number greator than 1 -------------------------------
num=int(input("Enter a number: "))
is_prime=True
if num>1:
    for i in range(2,num):
        if(num%i==0):
            is_prime=False
            break
    if is_prime:
        print(num, "is a prime number")
    else:
        print(num, "is not a prime number")

#---------------------Unique Items-------------------------
items =["Orange ","Apple","Mango","Orange","Apple"
         ,"Banana","Pineapple","Mango"]
unique_items=set()
for item in items:
    if item not in unique_items:
        print(item)
    unique_items.add(item)
