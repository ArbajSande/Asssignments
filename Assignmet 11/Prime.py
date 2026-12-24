def Prime(n):
    if n ==0 or n ==1:
        return True
    for i in range(2,n):
        if n%i==0:
            return True
    
def main():
    no = int(input("Enter a Number:"))
    Ans=Prime(no)
    if Ans:
     print(no,"is not a Prime Number")
    else:
        print(no,"is prime number")
     
if __name__ == "__main__":
    main()