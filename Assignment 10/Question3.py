def Facto(n):
    fact= 1
    for i in range(1,n+1):
        fact = fact*i
    return fact
def main():
    no = int(input("Enter a Number:"))
    Ans =Facto(no)
    print("Factorial of No is :",Ans)
     
if __name__ == "__main__":
    main()