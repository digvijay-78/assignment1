from dao.empdao import Empdao
class Empservice:
    def addemp(self,emp):
        print("service: add emp request")
        dao=Empdao()
        dao.saveemp(emp)