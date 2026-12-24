def Manage_Budget():
    try:
        Income = float(input("Enter your monthly salary : "))
        Needs = float(input("Enter your monthly amount of needs : "))
        Wants = float(input("Enter your monthly amount of wnats : "))

    except ValueError:
        print("Enter the amount in numeric values!")

    if Income <= 0:
        print("Enter valid amount of income!")

    savings = Income - (Needs + Wants)

    print("\n--MONTHLY INCOME--")
    print(f"{Income}")
    
    if savings <= 0:
        print(f"!Warning you savings are  ${svaings:.2f}")
    else:
        print(f"Your savings are: ${savings:.2f}")

        Needs_pct = (Needs/Income) * 100
        Wants_pct = (Wants/Income) * 100
        savings_pct = (savings/Income) * 100

        print(f"({Needs_pct}%) : ${Needs} ")
        print(f"({Wants_pct}%) : ${Wants}")
        print(f"({savings_pct}%) : ${savings}")

        if savings >= Income * 0.2:
            print("Your savings are perfectly well")
        else:
            print(f"you need to low thw budget in {Wants}")

if __name__ == "__main__":
    Manage_Budget()
        




    