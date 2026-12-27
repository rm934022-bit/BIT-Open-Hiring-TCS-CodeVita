n=int(input())
temp=n
reverse=0
while temp>0:
    reverse=reverse*10+temp%10
    temp//=10
if n==reverse:
    print("Palindrome")
else:
    print("Not Palindrome")