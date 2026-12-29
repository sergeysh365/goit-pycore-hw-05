
def input_error(func): # декоратор input_error з обробкою помилок
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except IndexError:
            return "Enter contact name please."
        except KeyError:
            return "Contact not found."
    return inner

def parse_input(user_input): # Функція розбирає введений користувачем рядок на команду та її аргументи.
    if not user_input.strip(): # Перевірка на порожній рядок
        return "", []
    cmd, *args = user_input.split()
    cmd = cmd.lower()
    return cmd, *args

@input_error # декоратор для обробки помилок
def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone # За ім'ям додаємо номер телефону 
    return "Contact added."

@input_error # декоратор для обробки помилок
def change_contact(args, contacts):
    name, new_phone = args
    if name not in contacts: # Перевіряємо, чи є ключ name у словнику
        raise KeyError
    contacts[name] = new_phone # Присвоєння нового телефону
    return "Contact updated."

@input_error # декоратор для обробки помилок
def show_phone(args, contacts):
    name = args[0]
    return contacts[name] # За ім'ям повертаємо номер телефону

@input_error # декоратор для обробки помилок
def show_all(contacts):
    if not contacts: 
        return "No contacts saved yet."
    else:
        return contacts # Повертаємо всі збережені контакти
   
def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()