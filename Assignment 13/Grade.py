def Grades(n):
    if n >= 75 :
        return "Destinction"
    elif n >= 60: 
        return "First Class"
    elif n>=50 :
        return "Just Passed"
    else:
        return "Failed"
def main():
    marks = int(input("Enter your Marks: "))
    Ans = Grades(marks)
    print(Ans)
if __name__ == "__main__":
    main()