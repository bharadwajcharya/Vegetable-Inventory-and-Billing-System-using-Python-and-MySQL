import mysql.connector as db
con=db.connect(user="root",password="root",host="localhost",database="miniproject",port=3307,auth_plugin='mysql_native_password')
cur=con.cursor()
def ownerdata():
    cur.execute("select * from owner")
    data=cur.fetchall()
    columns=[col[0] for col in cur.description]
    print("|".join(columns))
    print("-"*40)

    for row in data:
        print("|".join(str(i) for i in row))
    return("availble vegetables")
ownerdata()

def userdata():
    cur.execute("select *from users")
    data=cur.fetchall()
    coloumns=[col[0] for col in cur.description]
    print("|".join(coloumns))
    print("-"*40)
    for rows in data:
        print("|".join(str(i) for i in rows))
    return("selected items")
userdata()

def customerdetails():
    cur.execute("select * from userdeatils")
    data=cur.fetchall()
    colums=[col[0] for col in cur.description]
    print("|".join(colums))
    print("-"*50)
    for row in data:
        print("|".join(str(i) for i in row))
    con.commit()

def profititem():
    cur.execute('select uvegetables,profit from users')
    data=cur.fetchall()
    colums=[col[0] for col in cur.description]
    print(' | '.join(colums))
    print('-'*40)
    for row in data:
        print(' | '.join(str(i) for i in row))
    cur.execute('select profit from users')
    total=cur.fetchall()
    totalprofit=0
    for i in total:
        for j in i:
            totalprofit=totalprofit+j
    print('Total revenue itemized profit',totalprofit)
def quantityupdate():
    cur.execute("select uquantity from users where uvegetables=%s",[veg])
    uquantity=cur.fetchone()[0]
    cur.execute("select quantity from owner where vegetables=%s",[veg])
    owner_qty=cur.fetchone()[0]
    new_qty=owner_qty+uquantity
    cur.execute("update owner set quantity=%s where vegetables=%s",[new_qty,veg])
    con.commit()
def usersqty():
    quant=float(input("enter quantity"))
    cur.execute("select quantity,cost,price from owner where vegetables=%s",[veg])
    row=cur.fetchone()
    owner_qty,price,cost=row
    diff=price-cost
    if owner_qty>=quant:
        total_price=float(price)*quant
        total_profit=float(diff)*quant
        
        cur.execute("""insert into users values(%s,%s,%s,%s)""",[veg,quant,total_price,total_profit])
        
        new_qty=float(owner_qty) - quant
        cur.execute("update owner set quantity=%s where vegetables=%s",[new_qty,veg])
        con.commit()
    else:
        print("you are selected item quantity is not availble")
runs=True
readdetails=True
while runs:
    print("1.owner")
    print("2.user")
    print("3.exit")
    section=int(input("please select any option:"))
    while True:
        if section==1:
            if readdetails==True:
                userrname=input("enter username :")
                password=int(input("enter password"))
                readdetails=False
            if userrname=="chary" and password==12345:
                print("1.add")
                print("2.remove")
                print("3.update")
                print("4.view inventary")
                print("5.view users details")
                print("6.total revenue itemized profit")
               
                print("7.exit")
                inventory=int(input("enter your option"))
                if inventory==1:
                    veg=input("enter vegetables :")
                    cur.execute("select count(*) from owner where vegetables=%s",[veg])
                    cnt=cur.fetchone()[0]
                    if cnt==0:
                        cost=float(input("enter  veg cost"))
                        quantity=float(input("enter quantity"))
                        price=float(input("enter  price"))
                        cur.execute('''insert into owner values(%s,%s,%s,%s)''',[veg,cost,quantity,price])
                        con.commit()
                        ownerdata()
                                       
                    else:
                        print("veg item  is already availble")
                elif inventory==2 :
                    veg=input("enter  veg item  remove in list")
                    cur.execute("select count(*) from owner where vegetables=%s",[veg])
                    cnt=cur.fetchone()[0]
                    if cnt>0:
                        cur.execute('''delete from owner where vegetables=%s''',[veg])
                        con.commit()
                        ownerdata()
                    else:
                        print("veg not availble")
                elif inventory==3 :
                    veg=input("enter updated veg items")
                    cur.execute("select count(*) from owner where  vegetables=%s",[veg])
                    cnt=cur.fetchone()[0]
                    if cnt>0:
                        quan=int(input("enter up quantity"))
                        cost=int(input("enter up cost"))
                        price=int(input("enter up price"))
                        cur.execute("update owner set cost=%s,quantity=%s,price=%s where vegetables=%s",[cost,quan,price,veg])
                        con.commit()
                        ownerdata()
                    else:
                        print("veg item not in list")
                elif  inventory==4:
                    
                    ownerdata()
                elif inventory==5:
                    customerdetails()
                    userdata()
                elif inventory==6:
                    profititem()
               
                    
                    
                elif inventory==7:
                    break
                    
                else:
                    print("select correct options")
                    continue
            else:
                print('please give correct username or password')
                continue
        elif section==2:
            print("1.add cart")
            print("2.remove cart")
            print("3.modify cart")
            print("4.view cart")
            print("5.billing")
            print("6.exit")
            cart=int(input("enter option"))
            
                
            if cart==1:
                
                veg=input("enter veg item")
                cur.execute("select count(*) from owner where vegetables=%s",[veg])
                cnt=cur.fetchone()[0]
                cur.execute("select count(*) from users where uvegetables=%s",[veg])
                count=cur.fetchone()[0]
                if cnt>0 and count==0:
                    usersqty()
                    #print("enter item is inserted in cart",veg)
                elif count>0:
                    quantityupdate()
                    cur.execute("delete from users where uvegetables=%s",[veg])
                    usersqty()
                else:
                    print("enter item item not availble")
                    
                
            elif cart==2:
                veg=input("enter remove item ")
                cur.execute("select count(*) from users where uvegetables=%s",[veg])
                cnt=cur.fetchone()[0]
                if cnt>0:
                    quantityupdate()
                    cur.execute("delete from users where uvegetables=%s",[veg])
                    con.commit()
                    print("veg item is removed")
                else:
                    print("remove item not availble")
                    
            elif cart==3:
                veg=input("enter vegitem modify")
                cur.execute("select count(*) from users where uvegetables=%s",[veg])
                cnt=cur.fetchone()[0]
                if cnt>0:
                    quantityupdate()
                    cur.execute("delete from users where uvegetables=%s",[veg])
                    usersqty()
                    print("veg item modify")
                else:
                    print("veg item not availble")
                    
            elif cart==4:
                
                
                cur.execute('select uvegetables,uquantity,uprice from users')
                data=cur.fetchall()
                colums=[col[0] for col in cur.description]
                print(' | '.join(colums))
                print('-'*40)
                for row in data:
                    print(' | '.join(str(i) for i in row))
                    
            elif cart==5:
                
                customername=input('enter customer name')
                while True:
                    phnno=input('enter customer mobile number :')
                    if phnno.isdigit() and len(phnno)==10 and phnno[0] in '9876':
                        break
                    else:
                        print('give correct mobile number')
                cur.execute('insert into userdeatils values(%s,%s) ',[customername,phnno])
                con.commit()
                cur.execute('select uprice from users')
                total=0
                totalamount=cur.fetchall()
                for i in totalamount:
                    total=total+i[0]
                userdata()
                print("you are total bill is ",total)
            elif cart==6:
                break
                prinnt("exit..")
            
                
            
            
            else:
                print("select correct option")


                
                
        elif section==3:
            print("exiting..")
            runs=False
            break
            
        else:
            print("enter correct option")
            break
                        


    

cur.close()
con.close()






































