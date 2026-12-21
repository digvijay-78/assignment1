from dao.inventory_dao import Inventorydao
from dao.product_dao import Productdao
class Inventoryservice:
    def __init__(self):
        self.dao=Inventorydao()
        self.pdao=Productdao()
        self.days=30
    def stock(self):
        return self.dao.stock_dao()
    def low(self):
        return self.dao.low_dao()
    def expiry(self):
        return self.dao.expiry_dao(self.days)
    def adjust_list(self):
        return self.dao.list_dao()
    def adjust(self,uid,t,qty,reason,sid):
        data=self.pdao.find_by_uid(uid.strip().upper())
        if len(data)==0:
            print("product not found.")
            return False
        p=data[0]
        if qty<=0:
            print("quantity must be greater than 0.")
            return False
        if t=="DECREASE" and qty>p[6]:
            print("cannot decrease by",qty,"- only",p[6],"in stock. Stock can never be negative.")
            return False
        return self.dao.adjust_dao(p[0],t,qty,reason,sid)