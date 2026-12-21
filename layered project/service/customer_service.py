from dao.customer_dao import Customerdao

class customerservice:
    def __init__(self):
        self.dao=Customerdao()
    def add_cus(self,data):
        if data.name.strip()=="":
            print("name cannot be empty.")
            return False
        if not data.phone.isdigit() or len(data.phone)!=10:
                 print("phone must be 10 digits.")
                 return False
        
        if self.findc_phone_service(data.phone) is not None:
            print("customer already exists with this number")
            return False
        return self.dao.insert_customer_dao(data)>=0
    def getc_all_service(self):
        return self.dao.get_allc_dao()
    def findc_phone_service(self,p):
        data=self.dao.findc_phone_dao(p)
        if len(data)==0:
            return None
        return data[0]
    def searchc_service(self,t):
        return self.dao.searchc_dao(t)
    def update_cust_service(self,i,n,p,a):
        if not p.isdigit() or len(p)!=10:
            print("phone must be 10 digits.")
            return False
        o=self.findc_phone_service(p)
        if self.findc_phone_service(p) is not None and o[0]!=i:
            print("this no belong already existing customer")
            return False
        return self.dao.updatec_dao(i,n,p,a)>=0
    def chistory_service(self,i):
        return self.dao.chistory_dao(i)
    def cspend(self,i):
        return self.dao.cspend_dao(i)