inventory = {}
def add_item(item,price,stock):
    if item in inventory:
        print(f"Error: Item '{item}' already exists.")
    else:
        inventory[item]={
            'price':float(price),
            'stock':int(stock)
        }
          
        print(f"Item '{item}' added successfully.")
def update_stock(item,quantity):
    if item in inventory:
        stock=inventory[item]['stock']
        stock+=quantity
        if stock > 0:
            inventory[item]['stock']=stock
            print(f"Stock for '{item}' updated successfully.")
        else:
            print(f"Error: Insufficient stock for '{item}'.")
    else:
        print(f"Error: Item '{item}' not found.")

def check_availability(item):
    if item in inventory:
        return inventory[item]['stock']
    else:
        return "Item not found"
def sales_report(sales):
    total=0
    for item,stock in sales.items():
        if item in inventory:
            if stock:
                inventory[item]['stock']-=stock
                total+=stock*inventory[item]['price']
            else:
                print(f"Error: Insufficient stock for '{item}'.")
        else:
            print(f"Error: Item '{item}' not found.")
    return f'Total revenue: ${total:.2f}'