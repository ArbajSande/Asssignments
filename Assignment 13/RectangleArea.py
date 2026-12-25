def area(no1,no2):
    return no1*no2

def main():
    length = int(input("Enter Length of Rectangle: "))
    width = int(input("Enter width of Rectangle: "))
    ans = area(length,width)
    print("Area of Rectangle is :",ans)

if __name__ == "__main__":
    main()