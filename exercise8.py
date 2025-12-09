class NegativeNumberError(Exception):
    """Exception when negative number occurs."""
    pass

class InsufficeientFundsError(Exception):
    """Custom exception raised when there are insufficient funds for a withdrawal."""
    pass


class BankAccount:
    
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    
    def deposit(self, amount):
        if amount < 0:
            raise NegativeNumberError("Sorry, you cannot deposit a negative amount. Please enter a positive number.")
        self.balance += amount
    
    def withdraw(self, amount):
        if amount < 0:
            raise NegativeNumberError("Sorry, you cannot withdraw a negative amount. Please enter a positive number.")
        if amount > self.balance:
            raise InsufficeientFundsError(f"Sorry, you do not have enough money. Your current balance is ${self.balance:.2f}, but you tried to withdraw ${amount:.2f}.")
        self.balance -= amount
    
    def show_balance(self):
        print(f"\n{'*'*60}")
        print(f"   ACCOUNT INFORMATION")
        print(f"{'*'*60}")
        print(f"   Account Holder: {self.owner}")
        print(f"   Current Balance: ${self.balance:.2f}")
        print(f"{'*'*60}\n")


def create_account():
    print("\n" + "="*60)
    print("   WELCOME TO OUR BANK - CREATE YOUR ACCOUNT")
    print("="*60 + "\n")
    
    try:
        owner = input("What is your name? ").strip()
        if not owner:
            raise ValueError("Your name cannot be empty. Please try again.")
        
        balance_input = input("How much money do you want to deposit initially? $")
        balance = float(balance_input)
        
        if balance < 0:
            raise ValueError("You cannot have a negative starting balance. Please enter a positive number.")
        
        print(f"\nGreat! Account created successfully for {owner}!")
        return BankAccount(owner, balance)
    
    except ValueError as e:
        print(f"\nOops! Something went wrong: {e}")
        print("Please try again later.\n")
        return None


def main():
    account = create_account()
    
    if account is None:
        print("We could not create your account. Please try again later.")
        return
    
    print(f"\nHello {account.owner}! Welcome to our bank. Let's manage your account!\n")
    
    while True:
        print("="*60)
        print("   WHAT WOULD YOU LIKE TO DO TODAY?")
        print("="*60)
        print("   1. Deposit Money")
        print("   2. Withdraw Money")
        print("   3. Check Your Balance")
        print("   4. Exit")
        print("="*60)
        
        choice = input("\nPlease choose an option (1-4): ").strip()
        
        try:
            if choice == "1":
                amount = float(input("\nHow much would you like to deposit? $"))
                account.deposit(amount)
            
            elif choice == "2":
                amount = float(input("\nHow much would you like to withdraw? $"))
                account.withdraw(amount)
            
            elif choice == "3":
                account.show_balance()
                continue
            
            elif choice == "4":
                print(f"\nThank you for banking with us, {account.owner}!")
                print("We hope to see you again soon. Goodbye!\n")
                break
            
            else:
                print("\nSorry, that's not a valid option. Please choose a number between 1 and 4.\n")
                continue
        
        except NegativeNumberError as e:
            print(f"\nWarning: {e}\n")
        
        except InsufficeientFundsError as e:
            print(f"\nWarning: {e}\n")
        
        except ValueError:
            print("\nOops! Please make sure you enter a valid number. Try again.\n")
        
        else:
            if choice in ["1", "2"]:
                print("\nPerfect! Your transaction was successful!")
                account.show_balance()
        
        finally:
            pass


if __name__ == "__main__":
    main()
