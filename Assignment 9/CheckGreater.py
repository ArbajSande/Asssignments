def Checkgreater(a,b):
    if a<b:
        return True
    else:
        return False
        
def main():
    no1 = int(input("Enter a first no:"))
    no2 = int(input("Enter a second no:"))
    Ans = Checkgreater(no1,no2)
    
    if Ans:
            print(no2,"is greater")
    else:
            print(no1, "is greater")
    
if __name__ == "__main__":
    main()      
    