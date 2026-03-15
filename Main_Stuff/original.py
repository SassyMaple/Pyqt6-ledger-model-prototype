

from collections import defaultdict as dd
import datetime
import random


def id_generator():
    while id not in id_lender_datab:
        id = random.randint(0,99999)
    return id
        

owingdic = dd(int)      #this is for dues of individual
backendinfo = {}       #this contains all transaction ids and amount owed by each person
person_history = {}
id_lender_datab = {}
oweddic = {}
idcash = {}


# just creation here btw
def addindividual(name):
    oweddic[name] = 0   #not sure abt this one
    owingdic[name] = 0
    person_history[name] = ('','','')


# New dues, Also recording date in so our custom credit score and all that
# can be calcaulted plus stats etcc
def addamountowing(unique_id, id_lender):
    id_lender_datab[unique_id] = id_lender
    name_list = []
    amt_ppl = int(input("Please enter how many ppl owe funds "))
    for i in range(amt_ppl):
        person = input("Enter name")
        name_list.append(person) 
    nf_date = datetime.datetime.now()
    trans_date = nf_date.strftime("%Y-%m-%d %H:%M:%S")
    total = 0
    for individual in name_list:
        amt = int(input("how much do they owe? "))
        total = total + amt
        oweddic[id_lender] += amt
        owingdic[individual] += amt
        backendinfo[unique_id][individual] = (amt, trans_date)
    idcash[unique_id] = total
    return "transaction has now been processed and updated"


def payment_made(name, amt, unique_id): #payee name
    total_trans = backendinfo[unique_id]
    # checking whether to eliminate all debt and thus alter person history
    if total_trans == amt:
        #updating owing and owed database
        oweddic[id_lender_datab[unique_id]] -= amt
        owingdic[name] -= amt
        old_date = backendinfo[unique_id][name][1]
        nf_date_today = datetime.datetime.now()
        today_date = nf_date_today.strftime("%Y-%m-%d %H:%M:%S")
        D1 = datetime.datetime(old_date[:4],old_date[5:7],old_date[8:10])
        D2 = datetime.datetime(today_date[:4],today_date[5:7],today_date[8:10])
        elapsed = (D2-D1).days
        payment_days = person_history[name][0] + elapsed
        trans_nums = person_history[name][1]+1

        # updating the history database
        person_history[name][1]= trans_nums
        avg_payment =  payment_days/trans_nums
        person_history[name][2]= avg_payment

        # removing the transaction from the payee's name/account on the backend database
        del backendinfo[unique_id][name]
        return "payment has now been recorded and the individual no longer owes debt for this transaction"
    else:
        oweddic[id_lender_datab[unique_id]] -= amt
        owingdic[name] -= amt
        backendinfo[unique_id][name] -= amt
        return "payment recorded and updated"
   

def my_liabilities(name):
    liabilities_list = []
    for ids in backendinfo:
        for ppl in ids:
            if ppl == name:
                liabilities_list.append([ids, id_lender_datab(ids) ,backendinfo[ids][name][0]])
    for info in liabilities_list:
        print(info)
    return "your total liabilities are", owingdic[name]


def expected_returns(lender):
    returns_ids = []
    for ids in id_lender_datab:
        if id_lender_datab[ids] == lender:
            returns_ids.append(ids)
    for transactions in backendinfo:
        if transactions in returns_ids:
            for key in backendinfo[transactions]:
                print(transactions ,key, backendinfo[transactions][key][0])
    return "total amount you are owed is", oweddic[lender]


def rectify_error(unique_id, etype):
    # remove_trans is under the assumption that no one has payed anything
    if etype == "remove_trans":
        oweddic[id_lender_datab[unique_id]] -= idcash[unique_id]
        for name in backendinfo[unique_id]:
            owingdic[name] -= backendinfo[unique_id][name][0]
        del backendinfo[unique_id]
        del id_lender_datab[unique_id]

