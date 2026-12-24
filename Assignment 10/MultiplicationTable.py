def Table(n):
    for i in range(1,11):
        return n * i

def main():
    no1 = int(input("Enter a no:"))
    Ans = []
    Ans =Table(no1)
    print("Multiplication Table ",Ans)
    
if __name__ == "__main__":
    main()