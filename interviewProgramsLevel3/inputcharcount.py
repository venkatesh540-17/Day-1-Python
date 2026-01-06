str = input("enter the number")
ch = input("Enter the char")

count = sum(1 for c in str if(ch==c))
print(count)