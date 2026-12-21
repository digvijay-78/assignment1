class Product:

    def __init__(self, product_uid, name, category_id,purchase_price, selling_price, stock_quantity
                 ,minimum_stock,expiry_date):
        self.product_uid= product_uid
        self.name =name
        self.category_id=category_id
        self.purchase_price=purchase_price
        self.selling_price=selling_price
        self.stock_quantity = stock_quantity
        self.minimum_stock = minimum_stock
        self.expiry_date = expiry_date
    def display_pro(self):
        print("UID: ",self.product_uid)
        print("NAME: ",self.name)
        print("PRICE:", self.selling_price)
        print("STOCK:", self.stock_quantity)

        
