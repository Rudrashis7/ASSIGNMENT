#CHECK IF THE NUMBER IS AN ODD OR EVEN NUMBER..
n=int(input("Enter the numbers you want:"))
if n%2==0:
    print("The number is an even number.")
else:
    print("The number is an odd number.")
#Sum of Integers from 1 to 50 Using a Loop
sum=0
for i in range(1,51):
    sum+=i
print("The sum of numbers from 1 to 50 is ",sum)
