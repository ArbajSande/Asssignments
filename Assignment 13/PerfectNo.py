def perfect(n):
    sum = 0
    for i in range(1,n):
        if n% i == 0:
            sum = sum +i
    return sum        

def main():
    number = int(input("Enter a number: "))
    
    ans = perfect(number)
    if ans == number:
        print(number,"is perfect number")
    else:
        print(number,"Not a perfect number")

if __name__ == "__main__":
    main()