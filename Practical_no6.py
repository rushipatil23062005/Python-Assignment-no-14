def Odd (no):
    if no % 2==1:
        print("the odd")
    else:
        print("otherwise false")   
        
        return  
def main():
    no=int(input("enter the number is :"))
    Ans=Odd(no)
    print(Ans)
if __name__ == "__main__":
    main()