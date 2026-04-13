class bank_account:
	def __init__(self, int_rate=0.01, balance=0):
		self.int_rate = int_rate
		self.balance = balance

	def deposit(self, amount):
		self.balance += amount
		print(f"Deposited {amount} dollars. New balance: {self.balance} dollars.")

	def withdraw(self, amount):
		if self.balance >= amount:
			self.balance -= amount
			print(f"Withdrew {amount} dollars. New balance: {self.balance} dollars.")
		else:
			print(f"Insufficient funds to withdraw {amount} dollars. Current balance: {self.balance} dollars.")

	def display_account_info(self):
		print(f"Balance: {self.balance} dollars, Interest Rate: {self.int_rate * 100}%")





class user:
	def __init__(self, name, email, ):
		self.name = name
		self.email = email
		self.account = bank_account(int_rate=0.02, balance=0)

	def display(self):
		print(f"name: {self.name}, email: {self.email}")
		self.account.display_account_info()

	def make_deposit(self, amount):
		self.account.deposit(amount)
		return self.account.balance

	def make_withdrawal(self, amount):
		self.account.withdraw(amount)
		print(f"{self.name} does not have enough funds to withdraw {amount} dollars.")
		return self.account.balance

	def display_user_balance(self):
		self.account.display_account_info()
		return self.account.balance


user1 = user("Ahmad", "ahmad@email.com")
user1.make_deposit(100), user1.make_deposit(50), user1.make_deposit(25), user1.make_withdrawal(30), user1.display_user_balance()

user2 = user("manar", "manar@email.com")
user2.make_deposit(200), user2.make_deposit(100), user2.make_withdrawal(50), user2.display_user_balance()