def Divisible(n):
    if n % 3==0 and n%5 ==0:
        return True
    else:
        return False

def main():
    no = int(input("Enter a no:"))
    Ans =Divisible(no)
    if Ans:
        print(no," is divisible by 3 and 5 ")
    else:
        print(no," is not divisible by 3 and 5 ")
        
    
if __name__ == "__main__":
    main()