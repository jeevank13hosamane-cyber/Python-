class ShoppingCart:
    def add_item(self, price):
        # Your code here: add price to self.total and return the new self.total
        self.total+=price
        return self.total

    def apply_discount(self, percent):
        # Your code here: subtract percent% of self.total from self.total,
        # print "Applied {percent}% discount: -{discount}", then return self.total
        discount=self.total*percent/100
        self.total-=discount
        print(f"Applied {percent}% discount: -{int(discount)}")
        return self.total

    def get_total(self):
        # Your code here: return self.total
        return int(self.total)

    def checkout(self):
        # Your code here: print "Thank you for shopping!"
        print("Thank you for shopping!")

cart = ShoppingCart()
cart.total = 0
highest = 0

n = int(input())
for _ in range(n):
    parts = input().split()
    if parts[0] == "ADD":
        new_total = cart.add_item(int(parts[1]))
        if new_total > highest:
            highest = new_total
    else:
        cart.apply_discount(int(parts[1]))

cart.checkout()
print(f"Total: ${cart.get_total()}")
print(f"Highest total reached: ${highest}")
