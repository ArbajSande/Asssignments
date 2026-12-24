def Reverse(n):
    reversed= 0
    while n >0:
        lastnum = n%10
        reversed = lastnum +reversed*10
        n = n//10
        
    return reversed
def main():
    no = int(input("Enter a Number:"))
    Ans=Reverse(no)
    if Ans == no:
        print("It is a palindrome number")
    else:
        print("It is not a palindrome number")
     
if __name__ == "__main__":
    main()
