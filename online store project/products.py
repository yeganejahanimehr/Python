import utils

# ---------- افزودن محصول ----------
def add_product(name, category, price, stock):
    products = utils.load_json("data/products.json")

    data = {
                "id": max(product["id"] for product in products) +1,
                "name": name,
                "category": category,
                "price": price,
                "stock": stock
                }

    products.append(data)

    utils.save_json("data/products.json", products)

    print("اضافه شد")

# ---------- حذف محصول ----------
def delete_product(id):
    products = utils.load_json("data/products.json")

    for product in products:
        if product["id"] == id:
            products.remove(product)
            break

    utils.save_json("data/products.json", products)

    print("حذف شد")

# ---------- ویرایش محصول ----------
def update_product(id, name, category, price, stock):
    products = utils.load_json("data/products.json")
        
    for product in products:
        if product["id"] == id:
            product["name"] = name
            product["category"] = category
            product["price"] = price
            product["stock"] = stock
            break
        
    utils.save_json("data/products.json", products)

    print("ویرایش شد")

# ---------- جستجوی محصول ----------
def search_product_by(choice):
    products = utils.load_json("data/products.json")

    if choice == "name":
        name = input("name: ")
        for product in products:
            if product["name"] == name:
                print(product)

    elif choice == "category":
        category = input("category: ")
        for product in products:
            if product["category"] == category:
                print(product)

# ---------- نمایش تمام محصولات ----------
def all_products():
    products = utils.load_json("data/products.json")

    for product in products:
        print(product["id"], product["name"])

# ---------- مرتب سازی محصولات ----------
def sort_products_by(choice):
    products = utils.load_json("data/products.json")

    if choice == "price":
        products.sort(key= lambda x: x["price"])
               
        for product in products:
            print(product)

    elif choice == "stock":
        products.sort(key= lambda x: x["stock"])
            
        for product in products:
            print(product)

# ---------------------------------------------------------------------------------------------------
def product_management():
    # ---------- منوی مدیریت محصولات ----------
    while True:
    
        print("""
            ===================================
            1- افزودن محصول
            2- حذف محصول
            3- ویرایش محصول
            4- جستجو براساس نام
            5- جستجو براساس دسته بندی
            6- نمایش تمام محصولات
            7- مرتب سازی براساس قیمت
            8- مرتب سازی براساس موجودی
            9- خروج
            ===================================
            """)
    
        choice = int(input("گزینه موردنظر را وارد نمایید: "))
                
    # ---------- افزودن محصول ----------
        if choice == 1:
            try:
                name = input("name: ")
                category = input("category: ")
                price = int(input("price: "))
                stock = int(input("stock: "))
                add_product(name, category, price, stock)
            except FileNotFoundError:
                print("فایل یافت نشد")
            except ValueError:
                print("داده وارد شده صحیح نمی‌باشد")
    
    # ---------- حذف محصول ----------
        elif choice == 2:
            try:
                id = int(input("id: "))
                delete_product(id)
            except FileNotFoundError:
                print("فایل یافت نشد")
            except ValueError:
                print("داده وارد شده صحیح نمی‌باشد")
    
    # ---------- ویرایش محصول ----------  
        elif choice == 3:
            try:
                id = int(input("id: "))
                name = input("name: ")
                category = input("category: ")
                price = int(input("price: "))
                stock = int(input("stock: "))
                update_product(id, name, category, price, stock)
            except FileNotFoundError:
                print("فایل یافت نشد")
            except ValueError:
                print("داده وارد شده صحیح نمی‌باشد")

    # ---------- جستجو براساس نام ----------
        elif choice == 4:
            try:
                search_product_by("name")
            except FileNotFoundError:
                print("فایل یافت نشد")

    # ---------- جستجو براساس دسته‌بندی ----------
        elif choice == 5:
            try:
                search_product_by("category")
            except FileNotFoundError:
                print("فایل یافت نشد")

    # ---------- نمایش تمام محصولات ----------
        elif choice == 6:
            try:
                all_products()
            except FileNotFoundError:
                print("فایل یافت نشد")

    # ---------- مرتب سازی براساس قیمت ----------
        elif choice == 7:
            try:
                sort_products_by("price")
            except FileNotFoundError:
                print("فایل یافت نشد")

    # ---------- مرتب سازی براساس موجودی ----------
        elif choice == 8:
            try:
                sort_products_by("stock")
            except FileNotFoundError:
                print("فایل یافت نشد")

    # ---------- خروج ----------
        elif choice == 9:
            print("بسته شد")
            break
    
    # ---------- ورودی نامعتبر ----------
        else:
            print("نامعتبر")