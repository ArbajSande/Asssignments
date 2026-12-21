def add(No1, No2): #function with parameter 
    result = 0
    result = No1 + No2
    return result

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    sum = add(No1, No2)
    print("The sum is:", sum)
    
if __name__ == "__main__":
    main()
