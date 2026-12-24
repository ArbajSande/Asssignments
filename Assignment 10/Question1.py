def table(n):
    result = []
    for i in range(1,11):
       result.append(n*i)
    return result

def main():
    no = int(input("Enter a no:"))
    Ans= table(no)
    print("Table of a number")
    for i in Ans:
     print(i, end=" ")
     
if __name__ == "__main__":
    main()