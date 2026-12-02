import utils

# ---------- ثبت محصولات سفارش ----------
def ordered_products():
        products = utils.load_json("data/products.json")

        count = int(input("number of products: "))

        ordered = []

        for i in range(count):
            id = int(input("product id: "))
            quantity = int(input("quantity: "))

            for product in products:
                if product["id"] == id:

                    if product["stock"] == 0:
                        print("کالا ناموجود است")
                        break
                    elif product["stock"] < quantity:
                        print("موجودی: ", product["stock"])
                        break
                    else:
                        product["stock"] - quantity

                    data = {
                        "name": product["name"],
                        "quantity": quantity,
                        "price": quantity * product["price"]
                    }
                    ordered.append(data)
                    break

        utils.save_json("data/products.json", products)

        return ordered

# ---------- ثبت سفارش ----------
def add_order():
        customers = utils.load_json("data/customers.json")
        customer = int(input("customer id: "))
        for c in customers:
            if c["id"] == customer:
                customer = c["name"]

        products = ordered_products()

        orders = utils.load_json("data/orders.json")

        data = {
                    "id": max(order["id"] for order in orders) +1,
                    "customer": customer,
                    "date": input("date: "),
                    "products": products,
                    "total": sum(product["price"] for product in products)
                }

        orders.append(data)

        utils.save_json("data/orders.json", orders)

        print("اضافه شد")

# ---------- حذف سفارش ----------
def delete_order(id):
        orders = utils.load_json("data/orders.json")

        for order in orders:
            if order["id"] == id:
                orders.remove(order)
                break

        utils.save_json("data/orders.json", orders)

        print("حذف شد")

# ---------- جستجوی سفارش ----------
def search_order(id):
        orders = utils.load_json("data/orders.json")

        for order in orders:
            if order["id"] == id:
                print(order)

# ---------------------------------------------------------------------------------------------------
def orders_management():
    # ---------- منوی مدیریت سفارش ----------
        while True:
    
            print("""
                ===================================
                1- ثبت سفارش
                2- حذف سفارش
                3- جستجوی سفارش
                4- خروج
                ===================================
                """)
    
            choice = int(input("گزینه موردنظر را وارد نمایید: "))
            
        # ---------- ثبت مشتری ----------  
            if choice == 1:
                try:
                    add_order()

                except FileNotFoundError:
                    print("فایل یافت نشد")
                except ValueError:
                    print("داده وارد شده صحیح نمی‌باشد")
    
        # ---------- حذف مشتری ----------
            elif choice == 2:
                try:
                    id = int(input("id: "))
                    delete_order(id)
                except FileNotFoundError:
                    print("فایل یافت نشد")
                except ValueError:
                    print("داده وارد شده صحیح نمی‌باشد")

        # ---------- جستجوی سفارش ----------
            elif choice == 3:
                try:
                    id = int(input("id: "))
                    search_order(id)
                except FileNotFoundError:
                    print("فایل یافت نشد")
                except ValueError:
                    print("داده وارد شده صحیح نمی‌باشد")

        # ---------- خروج ----------
            elif choice == 4:
                print("بسته شد")
                break
        # ---------- ورودی نامعتبر ----------
            else:
                print("نامعتبر")
