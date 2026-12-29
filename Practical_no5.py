def Even (no):
    if no % 2==0:
        print("the even")
    else:
        print("otherwise false")   
        return  
def main():
    no=int(input("enter the number is :"))
    Ans=Even(no)
    print(Ans)
if __name__ == "__main__":
    main()
    