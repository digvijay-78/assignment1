from dao.purchase_dao import Purchasedao
from dao.product_dao import Productdao
class Purchaseservice:
    def __init__(self) :
        self.dao=Purchasedao()
        self.pdao=Productdao()
    def find_pro(self,id):
        data=self.pdao.find_by_uid(id.strip().upper())
        if len(data)==0:
            return None
        return data[0]
    def save_pur_service(self,staff_id,item):
        if len(item)==0:
            print("no item selected")
            return None
        d=[]
        for p,q,price,ex in item:
            if q<=0 or price<=0:
                print("quantity and price must be greater than 0.")
                return None
            if price>float(p[5]):
                print("warning:",p[2],"CP cannot be SP")
            d.append((p[0],q,price,ex))
        return self.dao.savep_dao(staff_id,d)
    def get_all(self):
        return self.dao.get_pur_all_dao()
    def find_pur_service(self,i):
        d=self.dao.find_pur_dao(i)
        if len(d)==0:
            return None
        return d[0]
    def pur_item_service(self,i):
        return self.dao.item_purchase_dao(i)