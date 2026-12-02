import utils

# ---------- ثبت مشتری ----------
def add_customer(name, phone, city, vip):
    customers = utils.load_json("data/customers.json")

    data = {
            "id": max(customer["id"] for customer in customers) +1,
            "name": name,
            "phone": phone,
            "city": city,
            "vip": vip
            }

    customers.append(data)

    utils.save_json("data/customers.json", customers)

    print("ثبت شد")

# ---------- حذف مشتری ----------
def delete_customer(id):
    customers = utils.load_json("data/customers.json")

    for customer in customers:
        if customer["id"] == id:
            customers.remove(customer)
            break

    utils.save_json("data/customers.json", customers)

    print("حذف شد")

# ---------- ویرایش مشتری ----------
def update_customer(id, name, phone, city, vip):
    customers = utils.load_json("data/customers.json")
        
    for customer in customers:
        if customer["id"] == id:
            customer["name"] = name
            customer["phone"] = phone
            customer["city"] = city
            customer["vip"] = vip
            break
        
    utils.save_json("data/customers.json", customers)
        
    print("ویرایش شد")

# ---------- جستجوی مشتری ----------
def search_customer(id):
    customers = utils.load_json("data/customers.json")

    for customer in customers:
        if customer["id"] == id:
            print(customer)

# ---------- نمایش همه مشتریان ----------
def all_customers():
    customers = utils.load_json("data/customers.json")

    for customer in customers:
        print(customer["id"], customer["name"])

# ---------------------------------------------------------------------------------------------------
def customer_management():
        
    # ---------- منوی مدیریت مشتری ----------
    while True:

        print("""
            ===================================
            1- ثبت مشتری
            2- حذف مشتری
            3- ویرایش مشتری
            4- جستجوی مشتری
            5- نمایش همه مشتریان
            6- خروج
            ===================================
            """)

        choice = int(input("گزینه موردنظر را وارد نمایید: "))
        
    # ---------- ثبت مشتری ----------  
        if choice == 1:
            try:    
                name = input("name: ")
                phone = input("phone: ")
                city = input("city: ")
                vip = bool(input("vip: "))
                add_customer(name, phone, city, vip)
            except FileNotFoundError:
                print("فایل یافت نشد")
            except ValueError:
                print("داده وارد شده صحیح نمی‌باشد")

    # ---------- حذف مشتری ----------     
        elif choice == 2:
            try:    
                id = int(input("id: "))
                delete_customer(id)
            except FileNotFoundError:
                print("فایل یافت نشد")
            except ValueError:
                print("داده وارد شده صحیح نمی‌باشد")

    # ---------- ویرایش مشتری ----------  
        elif choice == 3:
            try:    
                id = int(input("id: "))
                name = input("name: ")
                phone = input("phone: ")
                city = input("city: ")
                vip = bool(input("vip: "))
                update_customer(id, name, phone, city, vip)

            except FileNotFoundError:
                print("فایل یافت نشد")
            except ValueError:
                print("داده وارد شده صحیح نمی‌باشد")

    # ---------- جستجوی مشتری ----------   
        elif choice == 4:
            try:
                id = int(input("id: "))
                search_customer(id)
            except FileNotFoundError:
                print("فایل یافت نشد")
            except ValueError:
                print("داده وارد شده صحیح نمی‌باشد")

    # ---------- نمایش همه مشتریان ----------
        elif choice == 5:
            try:
                all_customers()
            except FileNotFoundError:
                print("فایل یافت نشد")

    # ---------- خروج ----------
        elif choice == 6:
            print("بسته شد")
            break
        
    # ---------- ورودی نامعتبر ----------
        else:
            print("نامعتبر")