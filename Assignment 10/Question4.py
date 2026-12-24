def PrintEven(n):
    result = []
    for i in range(1,n+1):
        if i %2 == 0:
            result.append(i)
    return result
def main():
    no = int(input("Enter a Number:"))
    Ans=PrintEven(no)
    print("List of Even numbers:")
    for i in Ans:
        print(i,end =" ")
    
     
if __name__ == "__main__":
    main()