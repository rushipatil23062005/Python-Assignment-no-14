def Largeno(no, no1, no2):
    return max(no, no1, no2)

def main():
    no = int(input("Enter first number: "))
    no1 = int(input("Enter second number: "))
    no2 = int(input("Enter third number: "))

    Ans = Largeno(no, no1, no2)
    print("Largest number is:", Ans)

if __name__ == "__main__":
    main()