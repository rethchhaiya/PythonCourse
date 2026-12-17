
def interest_calculator(saving, interest, duration):
    interest = interest / 100
    for i in range(duration):
        saving += saving * interest

    print(f"Total saving: {saving:.2f}")

interest_calculator(50, 5.6, 30)
