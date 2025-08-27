from colorama import init, Fore, Style
init(autoreset=True)
accounts = {
    "3435": {"name": "Alice morgen", "balance": 7200, "id": "1234567"},
    "6789": {"name": "Bob charliton", "balance": 8000, "id": "2345678"},
    "3503": {"name": "Charlie smith", "balance": 2500, "id": "3456789"},
    "4162": {"name": "Diana ross", "balance": 5700, "id": "4567890"},
    "7853": {"name": "Edward norton", "balance": 3050, "id": "5678901"},
}
print(Fore.CYAN + Style.BRIGHT + "Welcome to the ATM")
attempts = 0
max_attempts = 3
user = None
pin = None
while attempts < max_attempts:
    pin = input("Enter your PIN: ")
    if pin in accounts:
        user = accounts[pin]
        print(Fore.GREEN + f"\n✅ PIN accepted! Welcome, {user['name']}!\n")
        break
    else:
        attempts += 1
        print(Fore.RED + f"❌ Wrong PIN. Attempts left: {max_attempts - attempts}\n")
if user is None:
    print(Fore.RED + "❌ Too many incorrect attempts. Your account is blocked.")
else:
    while True:
        print(Fore.CYAN + Style.BRIGHT + " MENU")
        print(Fore.YELLOW + "1. Check Balance")
        print(Fore.YELLOW + "2. Deposit Money")
        print(Fore.YELLOW + "3. Withdraw Money")
        print(Fore.YELLOW + "4. Exit")
        choice = input("Choose an option (1-4): ")
        if choice == "1":
            print(Fore.GREEN + f"\n💰 Your balance: ${user['balance']}")
            print(Fore.CYAN + f"🆔 Your ID: {user['id']}\n")
        elif choice == "2":
            try:
                amount = float(input("Enter deposit amount: "))
                if amount > 0:
                    user['balance'] += amount
                    print(Fore.GREEN + f"✅ Deposited ${amount}. New balance: ${user['balance']}\n")
                else:
                    print(Fore.RED + "❌ Invalid deposit amount.\n")
            except ValueError:
                print(Fore.RED + "❌ Please enter a valid number.\n")
        elif choice == "3":
            try:
                amount = float(input("Enter withdrawal amount: "))
                if 20 <= amount <= 300:
                    if amount <= user['balance']:
                        user['balance'] -= amount
                        print(Fore.GREEN + f"✅ Withdrawn ${amount}. New balance: ${user['balance']}\n")
                    else:
                        print(Fore.RED + "❌ Insufficient funds.\n")
                elif amount > 300:
                    print(Fore.YELLOW + "\n⚠️  Withdrawals above $300 require Name & ID verification.\n")
                    entered_name = input("Enter your full name: ").strip()
                    entered_id = input("Enter your 7-digit ID number: ").strip()
                    if entered_name.lower() == user['name'].lower() and entered_id == user['id']:
                        if amount <= user['balance']:
                            user['balance'] -= amount
                            print(Fore.GREEN + f"\n✅ Approved. {user['name']} (ID: {user['id']}) withdrew ${amount}.")
                            print(Fore.GREEN + f"Remaining balance: ${user['balance']}\n")
                        else:
                            print(Fore.RED + "❌ Insufficient funds.\n")
                    else:
                        print(Fore.RED + "❌ Name or ID verification failed.\n")
                else:
                    print(Fore.RED + "❌ Minimum withdrawal is $20.\n")
            except ValueError:
                print(Fore.RED + "❌ Please enter a valid number.\n")
        elif choice == "4":
            print(Fore.CYAN + f"\n👋 Thank you for using the ATM, {user['name']}. Goodbye!\n")
            break
        else:
            print(Fore.RED + "❌ Invalid choice. Try again.\n")