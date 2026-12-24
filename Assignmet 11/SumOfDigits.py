def Digits(n):
    sum = 0
    while n >0:
        lastnum = n%10
        sum = sum +lastnum
        n = n//10
        
    return sum
def main():
    no = int(input("Enter a Number:"))
    Ans=Digits(no)
    print("sum of Digits :",Ans)
    
     
if __name__ == "__main__":
    main()

