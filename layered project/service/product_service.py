from dao.product_dao import Productdao
class Productservice:
    def __init__(self):
        self.dao=Productdao()
    
    def get_uid(self):

        return self.dao.get_uid_dao()
    
    
    def add_product(self,data):
        if data.name.strip()=="":
            print("name cannot be empty")
            return False
        if data.purchase_price <=0 or data.selling_price <=0:
            print("price must be greater than 0")
            return False
        if data.selling_price < data.purchase_price:
            print("S.P cannot be lower than PP")
            return False
        if data.stock_quantity<0 or data.minimum_stock<0:
            print("stock cannot be negative")
            return False
        return self.dao.insert_product_dao(data)
    def get_all_product(self):
        return self.dao.display_product_dao()
    def search_pro(self,data):
        return self.dao.search_product_dao(data)
    def find_pro(self,i):
        data=self.dao.find_by_uid(i.strip().upper())
        if len(data)==0:
            return None
    
        return data[0]
    
    def update_detail(self,i,n,c_id,m_stock,ex):
        if n.strip()=="":
            print("name cannot be empty.")
            return False
    
        return self.dao.update_details_dao(i,n,c_id,m_stock,ex)>=0
    def update_price(self,u,p,s):
        if p<=0 or s<=0:
            print("price must greater than 0.")
    
            return False
        if s<p:
            print("SP cannot be lower than PP")
            return False
        return self.dao.update_prices_dao(u,p,s)>=0
    def change_status(self,u,s):
        return self.dao.update_status_dao(u,s)>=0
    def add_cat(self,n,gst):
        if n.strip()=="":
            print("category name cannot be empty.")
            return False
        if gst<0 or gst>28:
            print("gst must be between 0 and 28.")
            return False
        return self.dao.add_cat_dao(n,gst)
    def get_cat(self):
        return self.dao.get_cat_dao()