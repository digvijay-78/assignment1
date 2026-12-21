from dao.staff_dao import Staffdao
class Staffservice:
    def __init__(self) :
        self.dao=Staffdao()
        self.roles=["Admin","Manager","Cashier","Inventory Staff"]
    def login_sevice(self,i,pin):
        data=self.dao.logins_dao(i,pin)
        if len(data)==0:
            return None
        return data[0]
    def add_staff_service(self,data):
        if data.name.strip()=="":
            print("name cannot be empty.")
            return False
        if data.role not in self.roles:
            print("role must be one of:",self.roles)
            return False
        if data.salary<=0:
            print("salary must be greater than 0.")
            return False
        if not data.phone.isdigit() or len(data.phone)!=10:
            print("phone must be 10 digits.")
            return False
        if not (data.pin.isdigit() and len(data.pin)==4):
            print("PIN must be exactly 4 digits.")
            return False
        if self.find_phone(data.phone) is not None:
            print("an employee with this phone already exists.")
            return False
        return self.dao.insert_staff_dao(data)>=0
    def get_all(self):
        return self.dao.get_all_staff_dao()
    def find_id(self,i):
        data=self.dao.find_staff_id_dao(i)
        if len(data)==0:
            return None
        return data[0]
    def find_phone(self,p):
        data=self.dao.find_staff_phone_dao(p)
        if len(data)==0:
            return None
        return data[0]
    def search(self,t):
        return self.dao.search_staff_dao(t)
    def update_staff(self,i,n,p,r,s):
        if not p.isdigit() or len(p)!=10:
            print("phone must be 10 digits.")
            return False
        other=self.find_phone(p)
        if other is not None and other[0]!=i:
            print("this phone belongs to another employee.")
            return False
        if r not in self.roles or s<=0:
            print("invalid role or salary.")
            return False
        return self.dao.update_staff_dao(i,n,p,r,s)>=0
    def change_status(self,i,s):
        return self.dao.status_staff_dao(i,s)>=0
    def reset_pin(self,i,pin):
        if not (pin.isdigit() and len(pin)==4):
            print("PIN must be exactly 4 digits.")
            return False
        return self.dao.pin_staff_dao(i,pin)>=0
    def mark(self,i,d,s):
        return self.dao.staff_attend_dao(i,d,s)>=0
    def attend_list(self,d):
        return self.dao.attend_staff_list_dao(d)
    def bills(self):
        return self.dao.bill_staff_dao()
