from datetime import date,timedelta
from dao.report_dao import Reportdao
class Reportservice:
    def __init__(self):
        self.dao=Reportdao()
    def summary(self,start,end):
        rows=self.dao.day_dao(start,end)
        bills=0
        sub=0
        disc=0
        tax=0
        grand=0
        for r in rows:
            bills=bills+r[1]
            sub=sub+float(r[2])
            disc=disc+float(r[3])
            tax=tax+float(r[4])
            grand=grand+float(r[5])
        
        
        return rows,bills,round(sub,2),round(disc,2),round(tax,2),round(grand,2)
    def today(self):
        d=str(date.today())
        return self.summary(d,d)
    def week_range(self):
        t=date.today()
        return str(t-timedelta(days=6)),str(t)
    def month_range(self,y,m):
        first=date(y,m,1)
        if m==12:
            last=date(y,12,31)
        else:
            last=date(y,m+1,1)-timedelta(days=1)
        return str(first),str(last)
    def highest(self):
        return self.dao.high_dao()
    def lowest(self):
        return self.dao.low_sell_dao()
    def stock_sum(self):
        data=self.dao.stock_dao()
        if data is None:
            return 0,0,0
        return data
    def low_count(self):
        data=self.dao.low_count_dao()
        if data is None:
            return 0
        return data[0]
    def cat_sales(self):
        return self.dao.cat_dao()
    def profit(self,start,end):
        s,c=self.dao.profit_dao(start,end)
        s=float(s)
        c=float(c)

        return round(s,2),round(c,2),round(s-c,2)
    def top_cust(self):
        return self.dao.cust_dao()
    def pay_stats(self):
        return self.dao.pay_dao()
