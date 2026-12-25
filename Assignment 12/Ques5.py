def numbers(n):
    result = []
    for i in range(n,0,-1):
       result.append(i)
    return result

def main():
    no = int(input("Enter a no:"))
    Ans= numbers(no)
    print("list is: ",end="")
    for i in Ans:
     print(i, end=" ")
     
if __name__ == "__main__":
    main()