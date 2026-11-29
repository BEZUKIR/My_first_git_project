import csv
from datetime import datetime

def load_vacations(filename):
    res_lst=[]
    with open(filename, "r") as f:
        lst = csv.reader(f)
        next(lst)
        for row in lst:
            row[2] = datetime.strptime(row[2], "%m/%d/%Y").date()
            row[3] = datetime.strptime(row[3], "%m/%d/%Y").date()
            res_lst.append(row)
    return res_lst
    
my_lst=load_vacations('vacations_dataset.csv')
for row in my_lst:
    print(row)
