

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
oweddic = dd(int)
idcash = dd(int)
dic = dd(int)

oweddic = {'bailey': 800}
owingdic = {'sidak': 500}
backendinfo = {161278: {'sidak': (200, '2024-05-13 22:36:07')}, 1650: {'sidak': (400, 'xyz')}, 1612: {'Alan': (200, 'xyz')}}
id_lender_datab = {161278: 'bailey', 1650: 'bailey', 1612: 'bailey'}



# just creation here btw
def addindividual(name):
    oweddic[name] = 0   #not sure abt this one
    owingdic[name] = 0
    person_history[name] = [0,0,'']
    return(oweddic[name], owingdic[name])


# New dues, Also recording date in so our custom credit score and all that
# can be calcaulted plus stats etcc
def addamountowing(unique_id, id_lender, amount, payee):
    id_lender_datab[unique_id] = id_lender
    nf_date = datetime.datetime.now()
    trans_date = nf_date.strftime("%Y-%m-%d %H:%M:%S")
    if id_lender not in oweddic:   #rid
        oweddic[id_lender] = 0
    oweddic[id_lender] += amount
    if payee not in owingdic:   #rid
        owingdic[payee] = 0
    owingdic[payee] += amount
    if unique_id not in backendinfo:  #keep
        backendinfo[unique_id] = {}
    backendinfo[unique_id][payee] = (amount, trans_date)
    idcash[unique_id] += amount
    return(oweddic[id_lender])


def payment_made(name, amt, unique_id, lender): #payee name
    total_trans = backendinfo[unique_id][name][0]
    # checking whether to eliminate all debt and thus alter person history
    if total_trans == amt:
        #updating owing and owed database
        oweddic[lender] -= amt
        owingdic[name] -= amt
        old_date = backendinfo[unique_id][name][1]
        nf_date_today = datetime.datetime.now()
        today_date = nf_date_today.strftime("%Y-%m-%d %H:%M:%S")
        D1 = datetime.datetime(int(old_date[:4]),int(old_date[5:7]),int(old_date[8:10]))
        D2 = datetime.datetime(int(today_date[:4]),int(today_date[5:7]),int(today_date[8:10]))
        elapsed = (D2-D1).days
        if name not in person_history:             #rid
            person_history[name] = [0,0,'']
        payment_days = person_history[name][0] + elapsed
        trans_nums = person_history[name][1]+1

        # updating the history database
        person_history[name][1]= trans_nums
        avg_payment =  payment_days/trans_nums
        person_history[name][2]= avg_payment

        # removing the transaction from the payee's name/account on the backend database
        del backendinfo[unique_id][name]
        return oweddic[lender]                          #"payment has now been recorded and the individual no longer owes debt for this transaction"
    else:
        oweddic[id_lender_datab[unique_id]] -= amt
        owingdic[name] -= amt
        backendinfo[unique_id][name] -= amt
        return "payment recorded and updated"
   

def my_liabilities(name):
    liabilities_list = []
    for ids in backendinfo:
        for ppl in backendinfo[ids]:
            if ppl == name:
                liabilities_list.append([ids, id_lender_datab[ids] ,backendinfo[ids][name][0]])
    return (owingdic[name], liabilities_list)


def expected_returns(lender):
    returns_ids = []
    returns_list = []
    for ids in id_lender_datab:
        if id_lender_datab[ids] == lender:
            returns_ids.append(ids)
    for transactions in backendinfo:
        if transactions in returns_ids:
            for name in backendinfo[transactions]:
                returns_list.append([transactions ,name, backendinfo[transactions][name][0]])
    return (oweddic[lender], returns_list)


def rectify_error(unique_id, etype):
    # remove_trans is under the assumption that no one has payed anything
    if etype == "remove_trans":
        oweddic[id_lender_datab[unique_id]] -= idcash[unique_id]
        for name in backendinfo[unique_id]:
            owingdic[name] -= backendinfo[unique_id][name][0]
        del backendinfo[unique_id]
        del id_lender_datab[unique_id]



