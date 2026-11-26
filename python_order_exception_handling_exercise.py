products = {
    "laptop": 45000000,
    "mouse": 500000,
    "keyboard": 1200000,
    "monitor": 8000000
}

customer_name = input("Customer Name: ")
product_name = input("Product Name: ")

if customer_name != "":

    if product_name in products:

        try:
            quantity = input("Quantity: ")
            wallet_balance = input("Wallet Balance: ")

            quantity = int(quantity)
            wallet_balance = int(wallet_balance)

            price = products[product_name] * quantity

            if quantity <= 0:
                print("Check the 'product quantity'")

            else:

                if wallet_balance < 0:
                    print("Check your 'wallet balance'")

                elif wallet_balance >= price:
                    wallet_balance -= price

                    print("--------------------")
                    print("Order Summary:")
                    print("Product:", product_name)
                    print("Total price:", price)
                    print("Payment successful!")
                    print("Remaining balance:", wallet_balance)
                    print("--------------------")
                    
                else:
                    print("Insufficient wallet balance!")

        except ValueError:
            print("Value Error: Invalid numeric input!")

        finally:
            print("Order processing finished.")

    else:
        print("Product not Found!")

else:
    print("Please enter your name!")

