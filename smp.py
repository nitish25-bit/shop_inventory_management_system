class category():
    transactions = []
    shoppingcart =[]
    def __init__(self,product_name:str,product_price:float,product_quantity:int):
        self.product_name = product_name.lower()
        self.product_price = float(product_price)
        self.product_quantity = int(product_quantity)
        category.transactions.append(self)
    def __repr__ (self):
        return f"Name:{self.product_name}\nPrice:${self.product_price}\nQuantity_left:{self.product_quantity}"



item1 = category("laptop", 400, 10)#all the products are in usd
item2 = category("phone", 300, 10)#all the products are in usd
item3 = category("keyboard", 100, 10)#all the products are in usd
item4 = category("shirt", 40, 10)#all the products are in usd
item5 = category("shorts", 30, 10)#all the products are in usd
item6 = category("cap" , 10, 10)#all the products are in usd
item7 = category("eggs", 12, 10)#all the products are in usd
item8 = category("milk", 10, 10)#all the products are in usd


while True:
    print("Welcome to the shop:")
    print("1:View products\n2:View cart\n3:Checkout\n4:Exit")
    enteryourchoice = int(input("Enter your choice: "))
    if enteryourchoice == 1:
        for item in category.transactions:
            print(item)
            print(" ")
        whatproduct = input("what product would you like to purchase? :").lower()
        for item in category.transactions:
            if whatproduct == item.product_name:
                whatquantity = int(input("How many pieces? "))
                if whatquantity <= 0:
                    print("quantity must be atleast 1")
                elif whatquantity > item.product_quantity:
                    print("not enough in stock")
                else:
                    item.product_quantity -= whatquantity
                    print(f"Added {whatquantity} {item.product_name} to your cart")
                    category.shoppingcart.append({
                        "Product Name":item.product_name,
                        "Quantity": whatquantity,
                        "Price" : item.product_price,
                        "total_price": whatquantity * item.product_price                      
                        })
                    break
        else:
            print("no product found")

    elif enteryourchoice == 2:
        if not category.shoppingcart:
            print(f"No items in the cart")
        else:
            for cart_item in category.shoppingcart:
                name = cart_item["Product Name"]
                quantity = cart_item["Quantity"]
                price = cart_item["Price"]
                bill = quantity * price 
                

                #print(f"Product_name:{whatproduct}\nQuantity:{whatquantity}\nBill:{bill}")
                print(f"Product name: {name}")
                print(f"Quantity: {quantity}")
                print(f"Bill: ${bill}")
    elif enteryourchoice == 3:
        
        if not category.shoppingcart:
            print("no items in the cart\nnothing to checkout")
        else:
            total_bill = 0
            for cart_item in category.shoppingcart:
                total_bill += cart_item["Quantity"] * cart_item["Price"]
            print(category.shoppingcart)
            print(f"Your total bill is: ${total_bill}")
            print("thanks for shopping")

    elif enteryourchoice == 4: 
        print("Thanks for visiting")
        break

        

