def Vowel(a):
    if a =='a' or a == 'e'or a=='i'or a == 'o' or a == 'u':
        return True
    
def main():
    char = input("Enter a Character:")
    
    
    Ans = Vowel(char.lower())
    if Ans:
        print(char,"is Vowel")
    else:
        print(char,"is not Vowel")
    
     
if __name__ == "__main__":
    main()
