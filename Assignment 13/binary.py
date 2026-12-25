def binary(no,):
    bin= ""
    while no> 0:
        remind =no %2
        bin = str(remind) +bin
        no = no // 2
    return bin    
    

def main():
    number = int(input("Enter a number : "))
    
    ans = binary(number)
    print("binary number  is :",ans)

if __name__ == "__main__":
    main()