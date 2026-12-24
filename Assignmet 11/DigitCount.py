def Digits(n):
    count = 0
    while n >0:
        n = n//10
        count = count +1
    return count
def main():
    no = int(input("Enter a Number:"))
    Ans=Digits(no)
    print("Count of Digits :",Ans)
    
     
if __name__ == "__main__":
    main()