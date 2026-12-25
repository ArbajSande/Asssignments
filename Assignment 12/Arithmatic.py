def add(No1,No2):
    return No1+No2

def sub(No1,No2):
    return No1-No2

def mul(No1,No2):
    return No1*No2

def div(No1,No2):
    return No1/No2

def main():
    no1 = int(input("Enter first number: "))
    no2 = int(input("Enter Second number: "))
    print("Addition is:",add(no1,no2))
    print("Substraction is:",sub(no1,no2))
    print("Multiplication is:",mul(no1,no2))
    print("Division is:",div(no1,no2))
    

if __name__ == "__main__":
    main()