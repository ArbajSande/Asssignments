def Facto(n):
    Factors= []
    for i in range(1,n+1):
        if n % i == 0:
            Factors.append(i)
            
    return Factors
        
    
def main():
    no = int(input("Enter a Number:"))
    Ans = Facto(no)
    print("Factors of number are:", end="")
    for i in Ans:
        print(i , end= " ")
    
     
if __name__ == "__main__":
    main()
