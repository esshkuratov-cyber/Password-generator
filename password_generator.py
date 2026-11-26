import random
import string

uppercase_letters = string.ascii_uppercase
lowercase_letters = string.ascii_lowercase
numbers_letters = string.digits
symbols_letters = string.punctuation

def define_password_settings():
    cycle = True
    while cycle:
        minimum_length = None
        while minimum_length is None:
            try:
                minimum_length = int(input("Enter the password length (from 8 to 200): "))
                if minimum_length < 8:
                    print("Length must be equal or greater than 8\n")
                    minimum_length = None
                elif minimum_length > 200:
                    print("Length must be 200 or less\n")
                    minimum_length = None
            except ValueError:
                print("Type in only numbers\n")
        uppercase_usability = input("Do you want your password to contain uppercase letters? (y/n) ").strip().lower() == 'y'
        lowercase_usability = input("Do you want your password to contain lowercase letters? (y/n) ").strip().lower() =='y'
        numbers_usability = input("Do you want your password to contain numbers? (y/n) ").strip().lower() == 'y'
        symbols_usability = input("Do you want your password to contain any special symbols? (y/n) ").strip().lower() == 'y'
        if uppercase_usability or numbers_usability or symbols_usability or lowercase_usability:
            cycle = False
        else:
            print("You should choose at least one option\n")

    return minimum_length, [uppercase_usability, lowercase_usability , numbers_usability, symbols_usability]


def generate_password(length, settings):
    sum_settings = sum(settings)
    if not sum_settings:
        print("You should choose at least one option\n")
        return None
    password = ""
    all_letters = [uppercase_letters, lowercase_letters, numbers_letters, symbols_letters]
    chosen = []
    for i in range(0,4):
        if settings[i]:
            chosen.append(all_letters[i])
            password += random.choice(all_letters[i])
    for i in range(length-len(chosen)):
        which = random.randint(0, sum_settings-1)
        password += random.choice(chosen[which])
    chars = list(password)
    random.shuffle(chars)

    return ''.join(chars)


if __name__ == '__main__':
    length, settings = define_password_settings()
    pw = generate_password(length, settings)
    print(pw)