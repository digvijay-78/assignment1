class Customer:
    def __init__(self,name,phone,address):
        self.name=name
        self.phone=phone
        self.address=address
    def display_cusmodel(self):
        print("NAME:",self.name)
        print("PHONE:",self.phone)
        print("address:", self.address)