def make_catsound():
    print("Mjau, mjau")

def main():
    while True:
        print("1. Cat")
        print("Enter x to exit.")
        choice = input("Make your selection: ")
        
        match choice.lower():
            case '1':
                make_catsound()
            case 'x':
                break
            case _:
                print(f"Unrecognized input: {choice}" )


if __name__ == "__main__":
    main()