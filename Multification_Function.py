def Multiplication(No1,No2):
    result= 0
    result = No1 * No2
    return result

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    mul = Multiplication(No1, No2)
    print("The multiplication is:", mul)
    
if __name__ == "__main__":
    main()