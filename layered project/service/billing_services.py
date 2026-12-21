from datetime import date
from dao.billing_dao import Billingdao
from dao.product_dao import Productdao
from models.sales import Cartitem
class Billingservice:
    def __init__(self):
        self.dao=Billingdao()
        self.pdao=Productdao()
    def find_pro(self,uid):
        data=self.pdao.find_by_uid(uid.strip().upper())
        if len(data)==0:
            return None
        return data[0]
    def add_cart(self,cart,p,qty):
        if qty<=0:
            return False,"quantity must be greater than 0."
        if p[9]!="ACTIVE":
            return False,"this product is inactive and cannot be sold."
        if p[8] is not None and p[8]<date.today():
            return False,"this product is EXPIRED and cannot be sold."
        already=0
        old=None
        for c in cart:
            if c.product_id==p[0]:
                already=c.qty
                old=c
        left=p[6]-already
        if qty>left:
            return False,"not enough stock. You can add at most "+str(left)+" more."
        if old is not None:
            old.qty=old.qty+qty
        else:
            cart.append(Cartitem(p[0],p[1],p[2],qty,float(p[5]),float(p[4]),float(p[10])))
        return True,"added to cart."
    def calc(self,cart,pct):
        subtotal=0
        disc_total=0
        tax_total=0
        items=[]
        show=[]
        for c in cart:
            line=round(c.line_total(),2)
            disc=round(line*pct/100,2)
            taxable=round(line-disc,2)
            gst=round(taxable*c.gst/100,2)
            subtotal=subtotal+line
            disc_total=disc_total+disc
            tax_total=tax_total+gst
            items.append((c.product_id,c.qty,c.price,disc,taxable,c.cost,c.gst))
            show.append((c.name,c.qty,c.price))
        subtotal=round(subtotal,2)
        disc_total=round(disc_total,2)
        tax_total=round(tax_total,2)
        grand=round(subtotal-disc_total+tax_total,2)
        return subtotal,disc_total,tax_total,grand,items,show
    def save(self,cid,sid,sub,disc,tax,grand,pay,items):
         return self.dao.save_bill_dao(cid,sid,sub,disc,tax,grand,pay,items)
    def get_bill(self,bill_no):
        data=self.dao.header_dao(bill_no)
        if len(data)==0:
            return None
        return data[0],self.dao.items_dao(data[0][0])
    def bills(self,today):
        if today:
            return self.dao.today_dao()
        return self.dao.bills_dao()