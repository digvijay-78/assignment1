from datetime import date
from database.connection import Database
from dao.filedao import FileDao
from models.product import Product
from models.customer import Customer
from models.staff import Staff
from service.product_service import Productservice
from service.inventory_service import Inventoryservice
from service.customer_service import customerservice
from service.staff_service import Staffservice
from service.purchase_service import Purchaseservice
from service.billing_services import Billingservice
from service.report_service import Reportservice

cus=customerservice()
stf=Staffservice()
pur=Purchaseservice()
bil=Billingservice()
rep=Reportservice()
user=[0,"",""]

def show(head,rows):
    if len(rows)==0:
        print("No records found.")
        return
    print(head)
    for r in rows:
        line=""
        for x in r:
            line=line+str(x)+" | "
        print(line)

def print_bill(bill_no,customer,cashier,items,sub,disc,tax,grand,pay):
    print("----- D-MART BILL -----")
    print("Bill No:",bill_no)
    print("Customer:",customer,"| Cashier:",cashier)
    print("Product | Qty | Rate | Amount")
    for r in items:
        print(r[0],"|",r[1],"|",r[2],"|",round(float(r[2])*r[1],2))
    print("Subtotal:",sub)
    print("Discount:",disc)
    print("GST:",tax)
    print("Total:",grand)
    print("Payment:",pay)

def setup_database():
    Database().create_database()
    fd=FileDao()
    fd.create_table()
    if not fd.staff():
        fd.insert_admin()
        print("First run: admin created -> Staff ID 1, PIN 1234")

def login():
    for i in range(3):
        print("----- STAFF LOGIN -----")
        try:
            sid=int(input("Staff ID: "))
        except ValueError:
            print("Staff ID must be a number")
            continue
        pin=input("PIN: ")
        u=stf.login_sevice(sid,pin)
        if u is not None:
            user[0]=u[0]
            user[1]=u[1]
            user[2]=u[2]
            return True
        print("Wrong ID/PIN or inactive account.")
    print("Too many wrong attempts.")
    return False

def dashboard():
    rows,bills,sub,disc,tax,grand=rep.today()
    count,units,value=rep.stock_sum()
    print("Today's bills:",bills,"| Today's income: Rs.",grand)
    print("Products:",count,"| Stock units:",units,"| Low-stock products:",rep.low_count())

class Productc:
    def __init__(self):
        self.service=Productservice()
    def choose_cat(self):
        cats=self.service.get_cat()
        if len(cats)==0:
            print("No category yet. Add one first.")
            self.add_category()
            cats=self.service.get_cat()
            if len(cats)==0:
                return None
        show("ID | Category | GST %",cats)
        cid=int(input("Enter category ID: "))
        for c in cats:
            if c[0]==cid:
                return cid
        print("Wrong category ID.")
        return None
    def add_category(self):
        n=input("New category name: ")
        gst=float(input("GST percent (0 to 28): "))
        if self.service.add_cat(n,gst):
            print("Category added.")
        else:
            print("Category not added.")
    def add_product(self):
        cid=self.choose_cat()
        if cid is None:
            return
        uid=self.service.get_uid()
        if uid is None:
            return
        print("Product UID:",uid)
        name=input("Product name: ")
        pp=float(input("Purchase price: "))
        sp=float(input("Selling price: "))
        stock=int(input("Opening stock: "))
        m=int(input("Minimum stock: "))
        ex=input("Expiry date YYYY-MM-DD (press Enter if none): ")
        if ex=="":
            ex=None
        data=Product(uid,name,cid,pp,sp,stock,m,ex)
        if self.service.add_product(data):
            print("Product added. UID =",uid)
        else:
            print("Product not added.")
    def search_product(self):
        t=input("Enter product UID or name: ")
        show("UID | Name | Category | Cost | Price | Stock | Status",self.service.search_pro(t))
    def view_all(self):
        show("UID | Name | Category | Cost | Price | Stock | Status",self.service.get_all_product())
    def update_product(self):
        p=self.service.find_pro(input("Enter product UID: "))
        if p is None:
            print("Product not found.")
            return
        print("Press Enter to keep the old value.")
        name=input("Name ["+p[2]+"]: ")
        if name=="":
            name=p[2]
        cid=p[11]
        if input("Change category? (y/n): ").lower()=="y":
            n=self.choose_cat()
            if n is not None:
                cid=n
        m=input("Minimum stock ["+str(p[7])+"]: ")
        if m=="":
            m=p[7]
        else:
            m=int(m)
        ex=input("Expiry date ["+str(p[8])+"]: ")
        if ex=="":
            ex=p[8]
        if self.service.update_detail(p[1],name,cid,m,ex):
            print("Product updated.")
    def update_prices(self):
        p=self.service.find_pro(input("Enter product UID: "))
        if p is None:
            print("Product not found.")
            return
        print("Old purchase price:",p[4],"| Old selling price:",p[5])
        pp=float(input("New purchase price: "))
        sp=float(input("New selling price: "))
        if self.service.update_price(p[1],pp,sp):
            print("Prices updated.")
    def change_status(self):
        p=self.service.find_pro(input("Enter product UID: "))
        if p is None:
            print("Product not found.")
            return
        if p[9]=="ACTIVE":
            if input("Deactivate "+p[2]+"? (y/n): ").lower()=="y":
                self.service.change_status(p[1],"INACTIVE")
                print("Product deactivated.")
        else:
            if input("Activate "+p[2]+"? (y/n): ").lower()=="y":
                self.service.change_status(p[1],"ACTIVE")
                print("Product activated.")
    def prduct_menu(self):
        while True:
            print("\nProduct Management")
            print('''1. Add new products
2. Update product name, category, minimum stock, expiry
3. Search by product UID or name
4. Delete/deactivate products
5. View all products
6. Manage selling price and purchase price
7. Add category
8. go back to main page''')
            a1=input("enter the choice: ")
            try:
                match a1:
                    case "1":
                        self.add_product()
                    case "2":
                        self.update_product()
                    case "3":
                        self.search_product()
                    case "4":
                        self.change_status()
                    case "5":
                        self.view_all()
                    case "6":
                        self.update_prices()
                    case "7":
                        self.add_category()
                    case "8":
                        print("back to main page....")
                        break
                    case _:
                        print("invalid choice")
            except ValueError:
                print("Please enter numbers only.")

class Inventoryc:
    def __init__(self) :
        self.service=Inventoryservice()
    def adjust_stock(self,t):
        uid=input("Enter product UID: ")
        qty=int(input("Quantity: "))
        reason=input("Reason: ")
        if self.service.adjust(uid,t,qty,reason,user[0]):
            print("Stock updated.")
    def low_stock(self):
        rows=self.service.low()
        if len(rows)==0:
            print("All products have enough stock.")
        else:
            print("These products need restocking:")
            show("UID | Name | Stock | Min Stock | Status",rows)
    def inventory(self):
        while True:
            print("\nInventory Management")
            print('''1. View available stock
2. Increase stock (manual, e.g. stock found)
3. Decrease stock (manual, e.g. damaged or expired)
4. Low-stock alerts
5. Track stock adjustments
6. Track expiry dates for applicable products
7. go back to main page''')
            a2=input("enter your choice: ")
            try:
                match a2:
                    case "1":
                        show("UID | Name | Stock | Min Stock | Status",self.service.stock())
                    case "2":
                        self.adjust_stock("INCREASE")
                    case "3":
                        self.adjust_stock("DECREASE")
                    case "4":
                        self.low_stock()
                    case "5":
                        show("ID | Date | UID | Product | Type | Qty | Reason | By",self.service.adjust_list())
                    case "6":
                        print("Products expired or expiring within",self.service.days,"days:")
                        show("UID | Name | Stock | Expiry Date | Days Left",self.service.expiry())
                    case "7":
                        print("back to main page....")
                        break
                    case _:
                        print("invalid choice")
            except ValueError:
                print("Please enter numbers only.")

def pick_customer():
    c=cus.findc_phone_service(input("Enter customer phone: "))
    if c is None:
        print("Customer not found.")
    return c
def register_customer():
    name=input("Name: ")
    phone=input("Phone (10 digits): ")
    address=input("Address: ")
    if cus.add_cus(Customer(name,phone,address)):
        c=cus.findc_phone_service(phone)
        print("Customer registered. Customer ID =",c[0])
def update_customer():
    c=pick_customer()
    if c is None:
        return
    print("Press Enter to keep the old value.")
    name=input("Name ["+c[1]+"]: ")
    if name=="":
        name=c[1]
    phone=input("Phone ["+c[2]+"]: ")
    if phone=="":
        phone=c[2]
    address=input("Address ["+str(c[3])+"]: ")
    if address=="":
        address=c[3]
    if cus.update_cust_service(c[0],name,phone,address):
        print("Customer updated.")
def customer_history():
    c=pick_customer()
    if c is None:
        return
    print("Purchase history of",c[1])
    show("Bill No | Date | Subtotal | Discount | GST | Total | Payment",cus.chistory_service(c[0]))
def customer_spending():
    c=pick_customer()
    if c is None:
        return
    bills,total=cus.cspend(c[0])
    print("Customer:",c[1])
    print("Number of bills:",bills)
    print("Total spending: Rs.",total)
def customer_management():
    while True:
        print("\nCustomer Management")
        print('''1. Register customers
2. Search customer
3. View all customers
4. Update customer
5. View customer purchase history
6. Calculate total spending
7. Optional loyalty points in a later phase
8. go back to main page''')
        a4=input("enter the choice: ")
        try:
            match a4:
                case "1":
                    register_customer()
                case "2":
                    show("ID | Name | Phone | Address",cus.searchc_service(input("Enter name or phone: ")))
                case "3":
                    show("ID | Name | Phone | Address",cus.getc_all_service())
                case "4":
                    update_customer()
                case "5":
                    customer_history()
                case "6":
                    customer_spending()
                case "7":
                    print("Loyalty points will be added in a later phase.")
                case "8":
                    print("go back to main page")
                    break
                case _:
                    print("invalid choice")
        except ValueError:
            print("Please enter numbers only.")

staff_head="ID | Name | Phone | Role | Salary | Status"
def pick_staff():
    s=stf.find_id(int(input("Enter employee ID: ")))
    if s is None:
        print("Employee not found.")
    return s
def add_staff():
    name=input("Name: ")
    phone=input("Phone (10 digits): ")
    role=input("Role (Admin / Manager / Cashier / Inventory Staff): ").title()
    salary=float(input("Salary: "))
    pin=input("Set a 4-digit PIN: ")
    if stf.add_staff_service(Staff(name,phone,role,salary,pin)):
        s=stf.find_phone(phone)
        print("Employee added. Employee ID =",s[0])
def update_staff():
    s=pick_staff()
    if s is None:
        return
    print("Press Enter to keep the old value.")
    name=input("Name ["+s[1]+"]: ")
    if name=="":
        name=s[1]
    phone=input("Phone ["+s[2]+"]: ")
    if phone=="":
        phone=s[2]
    role=input("Role ["+s[3]+"]: ").title()
    if role=="":
        role=s[3]
    salary=input("Salary ["+str(s[4])+"]: ")
    if salary=="":
        salary=float(s[4])
    else:
        salary=float(salary)
    if stf.update_staff(s[0],name,phone,role,salary):
        print("Employee updated.")
def staff_status():
    s=pick_staff()
    if s is None:
        return
    if s[0]==user[0]:
        print("You cannot deactivate your own account.")
        return
    if s[5]=="ACTIVE":
        if input("Deactivate "+s[1]+"? (y/n): ").lower()=="y":
            stf.change_status(s[0],"INACTIVE")
            print("Employee is INACTIVE now.")
    else:
        if input("Activate "+s[1]+"? (y/n): ").lower()=="y":
            stf.change_status(s[0],"ACTIVE")
            print("Employee is ACTIVE now.")
def record_attendance():
    s=pick_staff()
    if s is None:
        return
    d=input("Date YYYY-MM-DD (press Enter for today): ")
    if d=="":
        d=str(date.today())
    st=input("Status (PRESENT / ABSENT / LEAVE): ").upper()
    if st!="PRESENT" and st!="ABSENT" and st!="LEAVE":
        print("Wrong status.")
        return
    if stf.mark(s[0],d,st):
        print("Attendance saved.")
def reset_pin():
    s=pick_staff()
    if s is None:
        return
    if stf.reset_pin(s[0],input("New 4-digit PIN: ")):
        print("PIN changed.")
def staff_management():
    while True:
        print("\nStaff Management")
        print('''1. Add employee
2. Update employee (name, phone, role, salary)
3. Manage active/inactive status
4. View all employees
5. Search employee
6. Record attendance
7. View attendance of a date
8. Track which employee generated a bill
9. Reset employee PIN
10. go back to main page''')
        a5=input("enter the choice: ")
        try:
            match a5:
                case "1":
                    add_staff()
                case "2":
                    update_staff()
                case "3":
                    staff_status()
                case "4":
                    show(staff_head,stf.get_all())
                case "5":
                    show(staff_head,stf.search(input("Enter name, phone or role: ")))
                case "6":
                    record_attendance()
                case "7":
                    d=input("Date YYYY-MM-DD (press Enter for today): ")
                    if d=="":
                        d=str(date.today())
                    show("ID | Name | Role | Status",stf.attend_list(d))
                case "8":
                    show("ID | Name | Role | Bills | Total Billed",stf.bills())
                case "9":
                    reset_pin()
                case "10":
                    print("go back to main page")
                    break
                case _:
                    print("invalid choice")
        except ValueError:
            print("Please enter numbers only.")

def record_purchase():
    items=[]
    while True:
        uid=input("Enter product UID (press Enter to finish): ")
        if uid=="":
            break
        p=pur.find_pro(uid)
        if p is None:
            print("Product not found. Add it in Product Management first.")
            continue
        print(p[2],"| stock:",p[6],"| old cost:",p[4])
        qty=int(input("Quantity received: "))
        price=float(input("Purchase price per unit: "))
        ex=input("Expiry date YYYY-MM-DD (press Enter if none): ")
        if ex=="":
            ex=None
        items.append((p,qty,price,ex))
    if len(items)==0:
        print("Purchase cancelled (no items).")
        return
    total=0
    print("UID | Product | Qty | Price | Amount")
    for p,qty,price,ex in items:
        print(p[1],"|",p[2],"|",qty,"|",price,"|",round(qty*price,2))
        total=total+qty*price
    print("Total purchase amount: Rs.",round(total,2))
    if input("Save this purchase? (y/n): ").lower()!="y":
        print("Purchase cancelled.")
        return
    pid=pur.save_pur_service(user[0],items)
    if pid is not None:
        print("Purchase saved. Purchase ID =",pid,"- stock updated.")
def show_purchase():
    i=int(input("Enter purchase ID: "))
    h=pur.find_pur_service(i)
    if h is None:
        print("Purchase not found.")
        return
    print("Purchase ID:",h[0],"| Date:",h[1],"| Received by:",h[2],"| Total: Rs.",h[3])
    show("UID | Product | Qty | Price | Amount",pur.pur_item_service(i))
def purchase_menu():
    while True:
        print("\nPurchase Management")
        print('''1. Record New Purchase (stock is added automatically)
2. Search Purchase
3. View All Purchases
4. View Purchase Details
5. Back to Main Menu''')
        a=input("Enter your choice: ")
        try:
            match a:
                case "1":
                    record_purchase()
                case "2":
                    show_purchase()
                case "3":
                    show("ID | Date | Received By | Total",pur.get_all())
                case "4":
                    show_purchase()
                case "5":
                    break
                case _:
                    print("Invalid choice")
        except ValueError:
            print("Please enter numbers only.")

bill_head="Bill No | Date | Customer | Cashier | Total | Payment"
def select_customer():
    phone=input("Customer phone (press Enter for walk-in customer): ")
    if phone=="":
        return None
    c=cus.findc_phone_service(phone)
    if c is None:
        print("Customer is not registered.")
        if input("Register now? (y/n): ").lower()=="y":
            name=input("Name: ")
            address=input("Address: ")
            if cus.add_cus(Customer(name,phone,address)):
                c=cus.findc_phone_service(phone)
    return c
def show_bill(bill_no):
    data=bil.get_bill(bill_no)
    if data is None:
        print("Bill not found.")
        return
    h=data[0]
    items=[]
    for r in data[1]:
        items.append((r[1],r[2],r[3]))
    print_bill(h[1],h[3],h[4],items,h[5],h[6],h[7],h[8],h[9])
def create_bill():
    c=select_customer()
    cid=None
    cname="Walk-in Customer"
    if c is not None:
        cid=c[0]
        cname=c[1]
    cart=[]
    while True:
        uid=input("Enter product UID (press Enter to finish): ")
        if uid=="":
            break
        p=bil.find_pro(uid)
        if p is None:
            print("Product not found.")
            continue
        print(p[2],"| Price: Rs.",p[5],"| In stock:",p[6])
        qty=int(input("Quantity: "))
        ok,msg=bil.add_cart(cart,p,qty)
        print(msg)
    if len(cart)==0:
        print("Cart is empty. Bill cancelled.")
        return
    pct=float(input("Discount % (0 to 20): "))
    while pct<0 or pct>20:
        pct=float(input("Discount must be between 0 and 20: "))
    sub,disc,tax,grand,items,show_items=bil.calc(cart,pct)
    pay=input("Payment method (CASH / UPI / CARD): ").upper()
    while pay!="CASH" and pay!="UPI" and pay!="CARD":
        pay=input("Type CASH, UPI or CARD: ").upper()
    print_bill("(not saved)",cname,user[1],show_items,sub,disc,tax,grand,pay)
    if input("Save this bill? (y/n): ").lower()!="y":
        print("Bill cancelled. Stock not changed.")
        return
    no=bil.save(cid,user[0],sub,disc,tax,grand,pay,items)
    if no is not None:
        print("Bill saved. Stock updated.")
        show_bill(no)
def billing():
    while True:
        print("\nBilling & Sales")
        print('''1. Create new bill
2. Search bill by bill number
3. View today's bills
4. View latest 50 bills
5. go back to main page''')
        a3=input("enter the choice: ")
        try:
            match a3:
                case "1":
                    create_bill()
                case "2":
                    show_bill(input("Enter bill number (example BILL1001): ").upper())
                case "3":
                    show(bill_head,bil.bills(True))
                case "4":
                    show(bill_head,bil.bills(False))
                case "5":
                    print("back to main page....")
                    break
                case _:
                    print("invalid choice")
        except ValueError:
            print("Please enter numbers only.")

def period_report(start,end):
    rows,bills,sub,disc,tax,grand=rep.summary(start,end)
    show("Date | Bills | Subtotal | Discount | GST | Total",rows)
    print("Bills:",bills,"| Subtotal:",sub,"| Discount:",disc,"| GST:",tax)
    print("Total income: Rs.",grand)
def monthly_report():
    y=int(input("Year (example 2026): "))
    m=int(input("Month (1-12): "))
    if m<1 or m>12:
        print("Month must be between 1 and 12.")
        return
    start,end=rep.month_range(y,m)
    period_report(start,end)
def gross_profit():
    c=input("1. Today  2. This month  3. All time : ")
    t=date.today()
    if c=="1":
        start=str(t)
        end=str(t)
    elif c=="2":
        start,end=rep.month_range(t.year,t.month)
    else:
        start="2000-01-01"
        end=str(t)
    sales,cost,profit=rep.profit(start,end)
    print("Sales (before GST): Rs.",sales)
    print("Cost of goods sold: Rs.",cost)
    print("Estimated gross profit: Rs.",profit)
def reports_menu():
    while True:
        print("\nSales & Business Reports")
        print('''1. Daily Sales Report
2. Weekly Sales Report (last 7 days)
3. Monthly Sales Report
4. Highest Selling Product
5. Lowest Selling Product
6. Total Products and Stock Units
7. Total Inventory Value
8. Category-wise Sales
9. Estimated Gross Profit
10. Most Valuable Customers
11. Payment Method Statistics
12. Back to Main Menu''')
        a=input("Enter your choice: ")
        try:
            match a:
                case "1":
                    d=input("Date YYYY-MM-DD (press Enter for today): ")
                    if d=="":
                        d=str(date.today())
                    period_report(d,d)
                case "2":
                    start,end=rep.week_range()
                    period_report(start,end)
                case "3":
                    monthly_report()
                case "4":
                    rows=rep.highest()
                    if len(rows)>0:
                        print("Highest selling product:",rows[0][1])
                    show("UID | Product | Units Sold",rows)
                case "5":
                    show("UID | Product | Units Sold",rep.lowest())
                case "6":
                    count,units,value=rep.stock_sum()
                    print("Total products:",count)
                    print("Total stock units:",units)
                case "7":
                    count,units,value=rep.stock_sum()
                    print("Total inventory value: Rs.",value)
                case "8":
                    rows=rep.cat_sales()
                    if len(rows)>0:
                        print("Best category:",rows[0][0])
                    show("Category | Units Sold | Sales",rows)
                case "9":
                    gross_profit()
                case "10":
                    show("Customer | Phone | Bills | Total Spent",rep.top_cust())
                case "11":
                    show("Payment Method | Bills | Amount",rep.pay_stats())
                case "12":
                    break
                case _:
                    print("Invalid choice")
        except ValueError:
            print("Please enter numbers only.")

def main_menu():
    while True:
        print("\n========================================")
        print("       D-MART MANAGEMENT SYSTEM")
        print("========================================")
        print("WELCOME,",user[1],"(",user[2],")")
        dashboard()
        print('''
1. Product Management
2. Inventory Management
3. Billing & Sales
4. Customer Management
5. Staff Management
6. Purchase Management
7. Sales Reports
8. Exit''')
        n=input("enter your choice: ")
        if n=="8":
            print("thankyou for visiting....")
            break
        if user[2]=="Cashier" and n!="3" and n!="4":
            print("Access denied. Cashier can use only Billing and Customer.")
            continue
        if user[2]=="Inventory Staff" and n!="1" and n!="2" and n!="6":
            print("Access denied. Inventory Staff can use only Product, Inventory and Purchase.")
            continue
        match n:
            case "1":
                Productc().prduct_menu()
            case "2":
                Inventoryc().inventory()
            case "3":
                billing()
            case "4":
                customer_management()
            case "5":
                staff_management()
            case "6":
                purchase_menu()
            case "7":
                reports_menu()
            case _:
                print("invalid choice")

try:
    setup_database()
    connected=True
except Exception as e:
    print("Could not connect to MySQL:",e)
    connected=False
if connected:
    if login():
        main_menu()
