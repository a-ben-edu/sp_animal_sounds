def make_catsound():
    print("Mjau, mjau")

def make_dogsound():
    print("Vov, vov")


def main():
    while True:
        print("1. Cat")
        print("2. Dog")
        print("Enter x to exit.")
        choice = input("Make your selection: ")
        
        match choice.lower():
            case '1':
                make_catsound()
            case '2':
                make_dogsound()
            case 'x':
                break
            case _:
                print(f"Unrecognized input: {choice}" )


if __name__ == "__main__":
    main()