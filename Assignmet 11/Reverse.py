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
    print("Reversed number :",Ans)
    
     
if __name__ == "__main__":
    main()
