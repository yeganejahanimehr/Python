import utils

# ---------- ارزش کل انبار ----------  
def inventory_value():
    products = utils.load_json("data/products.json")
    sum = 0
    for product in products:
        sum += product["price"] * product["stock"]
    print(sum)

# ---------- تعداد کل محصولات ----------
def products_count():
    products = utils.load_json("data/products.json")
    print(len(products))  
      
# ---------- تعداد مشتریان ----------  
def customers_count():
    customers = utils.load_json("data/customers.json")
    print(len(customers))
    
# ---------- تعداد مشتریان VIP ----------  
def vip_customers():
    customers = utils.load_json("data/customers.json")

    count = 0
    for customer in customers:
        if customer["vip"] == True:
            count += 1
    print(count)

    
# ---------- تعداد سفارش‌ها ----------  
def orders_count():
    orders = utils.load_json("data/orders.json")
    print(len(orders))
    
# ---------- تعداد محصولات ناموجود ----------  
def unavailable_products():
    products = utils.load_json("data/products.json")

    unavailable = []

    for product in products:
        if product["stock"] == 0:
            unavailable.append(product)
    print(unavailable)
    
# ---------- محصولات با موجودی کمتر از 5 ----------  
def less_than_5():
    products = utils.load_json("data/products.json")

    result = []
    for product in products:
        if product["stock"] < 5:
            result.append(product)

    for i in result:
        print(i)
    
# ---------- گران‌ترین محصول ----------  
def most_expensive():
    products = utils.load_json("data/products.json")

    expensive = products[0]

    for product in products:
        if product["price"] > expensive["price"]:
            expensive = product

    print(expensive)
    
# ---------- ارزان‌ترین محصول ----------  
def cheapest():
    products = utils.load_json("data/products.json")

    cheap = products[0]

    for product in products:
        if product["price"] > cheap["price"]:
            cheap = product

    print(cheap)   
    
# ---------- میانگین قیمت محصولات ----------  
def price_avg():
    products = utils.load_json("data/products.json")

    sum = 0
    for product in products:
        sum += product["price"]

    avg = sum / len(products)

    print(avg) 

# ---------------------------------------------------------------------------------------------------
def reports():
    # ---------- منوی مدیریت سفارش ----------
        while True:
    
            print("""
                ===================================
                1- ارزش کل انبار 
                2- تعداد کل محصولات 
                3- تعداد مشتریان 
                4- تعداد مشتریان VIP
                5- تعداد سفارش‌ها
                6- تعداد محصولات ناموجود
                7- محصولات با موجودی کمتر از 5 
                8- گران‌ترین محصول
                9- ارزان‌ترین محصول
                10- میانگین قیمت محصولات
                11- خروج
                ===================================
                """)
    
            choice = int(input("گزینه موردنظر را وارد نمایید: "))
            
        # ---------- ارزش کل انبار ----------  
            if choice == 1:
                inventory_value()

        # ---------- تعداد کل محصولات ----------
            elif choice == 2:
                products_count()
    
        # ---------- تعداد مشتریان ----------
            elif choice == 3:
                customers_count() 
           
        # ---------- تعداد مشتریان VIP ---------- 
            elif choice == 4:
                vip_customers() 
          
        # ---------- تعداد سفارش‌ها ----------  
            elif choice == 5:
                orders_count()

        # ---------- تعداد محصولات ناموجود ---------- 
            elif choice == 6:
                unavailable_products()
          
        # ---------- محصولات با موجودی کمتر از 5 ----------  
            elif choice == 7:
                less_than_5()

        # ---------- گران‌ترین محصول ----------  
            elif choice == 8:
                most_expensive()

        # ---------- ارزان‌ترین محصول ----------  
            elif choice == 9:
                cheapest()

        # ---------- میانگین قیمت محصولات ----------  
            elif choice == 10:
                price_avg()
  
        # -------------------- خروج --------------------
            elif choice == 11:
                print("برنامه بسته شد")
                break

        # -------------------- ورودی نامعتبر --------------------
            else:
                print("نامعتبر")