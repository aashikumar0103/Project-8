#collecting the base and power input from the user
base=int(input("Enter the base number: "))
n=int(input("Enter the power: "))

#starting the answer from 1
answer=1

#calculating the answer with for loop
for i in range(n):
    answer*=base
print("The answer is: ", answer)