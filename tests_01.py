# ╔══════════════════════════════════════════════════════════════╗
# ║                                                              ║
# ║   ██████╗  █████╗  ██████╗ ███████╗██╗     ███████╗          ║
# ║   ██╔══██╗██╔══██╗██╔════╝ ██╔════╝██║     ██╔════╝          ║
# ║   ██████╔╝███████║██║  ███╗█████╗  ██║     ███████╗          ║
# ║   ██╔══██╗██╔══██║██║   ██║██╔══╝  ██║     ╚════██║          ║
# ║   ██████╔╝██║  ██║╚██████╔╝███████╗███████╗███████║          ║
# ║   ╚═════╝ ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚══════╝╚══════╝          ║
# ║                                                              ║
# ║   Deductive Logic Game • Guess the Secret Number!            ║
# ║   Clues: "Pico" (digit right, place wrong)                   ║
# ║          "Fermi" (digit right, place right)                  ║
# ║          "Bagels" (no correct digits)                        ║
# ║   You have 10 tries to win!                                  ║
# ║                                               01.19.2026     ║
# ╚══════════════════════════════════════════════════════════════╝
                                                 

import random

def all_digits(s: str) -> bool:
    for val in s:
        if val.isdigit() == False:
            return False
    return True

def main():
    secret_number = str(random.randint(100, 999))
    count = 1
    while count < 11:
        test_number = input("Enter a three digit number:")
        if len(test_number) != len(secret_number) or \
            all_digits(test_number) == False:
            print("Invalid entry: Guess must be a three digit number.")
            count += 1
            continue
        
        # all digits correct
        if test_number[0] == secret_number[0] and \
           test_number[1] == secret_number[1] and \
           test_number[2] == secret_number[2]:
            print("\nCongratulations! You guessed the secret number!")
            print(f"Secret number is {secret_number} and guess is {test_number}")
            print(f"You took {count} tries to get it.\n")
            break
        # correct digit in correct place
        elif test_number[0] == secret_number[0] or \
           test_number[1] == secret_number[1] or \
           test_number[2] == secret_number[2]:
            print(f"Fermi - Corect digit in correct place {count}")
        # correct digit in wrong place
        elif test_number[0] == secret_number[1] or test_number[0] == secret_number[2] or \
           test_number[1] == secret_number[0] or test_number[1] == secret_number[2] or \
           test_number[2] == secret_number[0] or test_number[2] == secret_number[1]:
            print(f"Pico: Correct digit in the wrong place {count}")
        else:
            print(f"Bagels {count}")

        count += 1

    print("Done!")
    print(f"The secret number was {secret_number}.")


if __name__ == '__main__':
    main()
