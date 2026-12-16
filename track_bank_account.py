class Account:
    def deposit(self, amount):
        # Your code here: add amount to self.balance
        self.balance+=amount

    def describe(self):
        # Your code here: print f"{self.owner} has balance {self.balance}"
        print(f"{self.owner} has balance {self.balance}")

n = int(input())
accounts = []
for _ in range(n):
    owner, balance = input().split()
    a = Account()
    a.owner = owner
    a.balance = int(balance)
    accounts.append(a)

m = int(input())
for _ in range(m):
    idx, amount = input().split()
    accounts[int(idx) - 1].deposit(int(amount))

for a in accounts:
    a.describe()
