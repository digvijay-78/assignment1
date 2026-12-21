class Cartitem:
    def __init__(self,product_id,uid,name,qty,price,cost,gst):
        self.product_id=product_id
        self.uid=uid
        self.name=name
        self.qty=qty
        self.price=price
        self.cost=cost
        self.gst=gst
    def line_total(self):
        return self.price*self.qty
