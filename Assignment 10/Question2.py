def natural(n):
    sum = 0
    for i in range(1,n+1):
        sum = sum +i
    return sum
def main():
    no = int(input("Enter a natural number:"))
    Ans =natural(no)
    print("Sum of Natural No is :",Ans)
     
if __name__ == "__main__":
    main()