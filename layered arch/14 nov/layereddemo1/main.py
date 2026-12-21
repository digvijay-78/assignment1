from service.empservice import Empservice
from model.emp import Emp
print("welcome")
emp=Emp(1981,"raju",40000)
service=Empservice()
service.addemp(emp)

# welcome
# service: add emp request
# DAO :saving emp data
# emp saved successfully


# > select * from dbemp1;

# |  107 | aman  | 25425.00 |
# |  108 | kp    | 58952.00 |
# |  109 | hfuwh | 34891.00 |
# | 1981 | raju  | 40000.00 |
# +------+-------+----------+
# 9 rows in set (0.00 sec)

