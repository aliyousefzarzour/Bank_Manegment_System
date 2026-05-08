# Person class
class Person:
    def __init__(self, name, age, id):
        self.name = name
        self.age = age
        self.id = id

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("ID:", self.id)


# Customer class
class Customer(Person):
    def __init__(self, name, age, id, account_id, balance):
        super().__init__(name, age, id)
        self.account_id = account_id
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        self.balance += amount
        self.transactions.append("Deposit " + str(amount))

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough balance!")
        else:
            self.balance -= amount
            self.transactions.append("Withdraw " + str(amount))

    def display_info(self):
        super().display_info()
        print("Account ID:", self.account_id)
        print("Balance:", self.balance)


# Bank class
class Bank:
    def __init__(self):
        self.customers = []          # list
        self.accounts = {}           # dictionary
        self.transaction_stack = []  # stack

    def add_customer(self):
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        id = input("Enter ID: ")
        account_id = input("Enter account ID: ")
        balance = float(input("Enter balance: "))

        customer = Customer(name, age, id, account_id, balance)

        self.customers.append(customer)
        self.accounts[account_id] = balance

        print("Customer added!")

    def find_customer(self, account_id):
        for c in self.customers:   # linear search
            if c.account_id == account_id:
                return c
        return None

    def remove_customer(self):
        acc = input("Enter account ID to remove: ")
        customer = self.find_customer(acc)

        if customer:
            self.customers.remove(customer)  
            del self.accounts[acc]           
            print("Customer removed!")
        else:
            print("Customer not found")


    def deposit_money(self):
        acc = input("Enter account ID: ")
        customer = self.find_customer(acc)

        if customer:
            amount = float(input("Enter amount: "))
            customer.deposit(amount)
            self.accounts[acc] = customer.balance
            self.transaction_stack.append(("deposit", acc, amount))
        else:
            print("Customer not found")

    def withdraw_money(self):
        acc = input("Enter account ID: ")
        customer = self.find_customer(acc)

        if customer:
            amount = float(input("Enter amount: "))
            if amount <= customer.balance:
                customer.withdraw(amount)
                self.accounts[acc] = customer.balance
                self.transaction_stack.append(("withdraw", acc, amount))
            else:
                print("Not enough balance")
        else:
            print("Customer not found")

    def undo_last_transaction(self):
        if len(self.transaction_stack) == 0:
            print("No transactions")
            return

        last = self.transaction_stack.pop()
        action, acc, amount = last

        customer = self.find_customer(acc)

        if action == "deposit":
            customer.balance -= amount
        elif action == "withdraw":
            customer.balance += amount

        print("Last transaction undone")

    def show_all_customers(self):
        for c in self.customers:
            print("------")
            c.display_info()


# Menu system
bank = Bank()
while True:
    print("\n1. Add Customer")
    print("2. Remove Customer")
    print("3. Search Customer")
    print("4. Deposit")
    print("5. Withdraw")
    print("6. Undo")
    print("7. Show Customers")
    print("0. Exit")

    choice = input("Choose: ")

    if choice == "1":
        bank.add_customer()

    elif choice == "2":
        bank.remove_customer()

    elif choice == "3":
        acc = input("Enter account ID to search: ")
        customer = bank.find_customer(acc)

        if customer:
            customer.display_info()
        else:
            print("Customer not found")

    elif choice == "4":
        bank.deposit_money()

    elif choice == "5":
        bank.withdraw_money()

    elif choice == "6":
        bank.undo_last_transaction()

    elif choice == "7":
        bank.show_all_customers()

    elif choice == "0":
        break

    else:
        print("Wrong choice")