#Project:- Port Management

import random
import mysql.connector
con = mysql.connector.connect(host = 'localhost',
                              user = 'root',
                              password = 'root',
                              database = 'portmanagement')

# Sign to create an Account
def Signin():                                                                                            
     print("-----------------------------------------------------------------------------------------")
     u = input("Enter Username:=")
     p = int(input("Enter Password:="))
     c = 0
     cur = con.cursor()
     if u == "" or p == "":
          print('Please enter username and password')
     else:
          q = "insert into ID values('{}',{})".format(u,p)
          cur.execute(q)
          con.commit()
     print("-----------------------------------------------------------------------------------------")

# Login into Database     
def Login():                                                                                              
     print("-----------------------------------------------------------------------------------------")
     u = input("Enter Username:=")
     p = int(input("Enter Password:="))
     U = (u,)
     P = (p,)
     F = 0
     cur = con.cursor()
     q1 = "select Username from id"
     cur.execute(q1)
     d1 = cur.fetchall()
     for i in d1:
          if U == i:
               q2 = "select Password from id"
               cur.execute(q2)
               d2 = cur.fetchall()
               for j in d2:
                    if P == j:
                         F += 1
                         return True
     if F == 0:
          print('Please enter correct username and password')
          print("-----------------------------------------------------------------------------------------")

### Managemant of Goods

## Import
def Import():
     print("-----------------------------------------------------------------------------------------")
     I = input("From which nation the products came?:=")
     print("-----------------------------------------------------------------------------------------")
     dic = {}
     n = int(input("Enter the number of different type of products present inside the cargo:="))
     print("=========================================================================================")
     for i in range(n):
          Name = input("Enter the Name of the product:=")
          Quantity = float(input("Enter the amount of product present in the cargo(In Tonnes):="))
          dic[Name] = Quantity
          print("=========================================================================================")
     print("-----------------------------------------------------------------------------------------")

# Transport
     S = eval(input("To states the products need to be supplied:="))                                     
     print("-----------------------------------------------------------------------------------------")
     
# Management
     lc = {}                                                                                             
     rc = {}
     cc = {}
     for i in dic:
          if (i == 'Crude Oil' or i == 'CNG' or i == 'PNG' or i == 'LPG' or i == 'Olive oil' or
               i == 'Coconut oil' or i == 'Canola oil' or i == 'Avocado oil' or i == 'Peanut oil' or
               i == 'Sesame oil' or i == 'Safflower oil' or i == 'Grapeseed oil'):
               lc[i] = dic[i]
          elif (i == 'Coal' or i == 'Wood' or i == 'Coke' or i == 'Uranium' or i == 'Briquettes' or
                i == 'Iron ore' or i == 'Sulphur' or i == 'Unrosted iron pyrite' or i == 'Mica' or i == 'Gold' or
                i == 'Silver' or i == 'Diamond' or i == 'Copper' or i == 'Quartz' or i == 'Gypsum' or i == 'Florite'
                or i == 'Lead' or i == 'Zinc' or i == 'Tungsten' or i == 'Feldspar' or i == 'Magnesium'):
               rc[i] = dic[i]
          elif (i == 'Meat' or i == 'Seafood' or i == 'Sauces' or i == 'Salad Dressings' or i == 'Frozen Foods' or
                i == 'Dairy' or i == 'Cereals' or i == 'Fruit' or i == 'Vegetables' or
                i == 'Electrical appliences' or i == 'Machines' or i == 'Medicine'):
               cc[i] = dic[i]

# Storage
     cur = con.cursor()                                                                                    
     Q1 = "select Name from liquidcargo"
     cur.execute(Q1)
     d1 = cur.fetchall()
     for i in d1:
          for j in lc:
               J = (j,)
               n = lc[j]
               if i == J:
                    q = "update liquidcargo set Quantity = Quantity + {} where Name = '{}'".format(n,j)
                    cur.execute(q)
                    con.commit()
                              
     Q2 = "select Name from rawcargo"
     cur.execute(Q2)
     d2 = cur.fetchall()
     for i in d2:
          for j in rc:
               J = (j,)
               n = rc[j]
               if i == J:
                    q = "update rawcargo set Quantity = Quantity + {} where Name = '{}'".format(n,j)
                    cur.execute(q)
                    con.commit()
                              
     Q3 = "select Name from containercargo"
     cur.execute(Q3)
     d3 = cur.fetchall()
     for i in d3:
          for j in cc:
               J = (j,)
               n = cc[j]
               if i == J:
                    q = "update containercargo set Quantity = Quantity + {} where Name = '{}'".format(n,j)
                    cur.execute(q)
                    con.commit()

## Export
def Export():
     print("-----------------------------------------------------------------------------------------")
     S = input("From which state the products came?:=")
     print("-----------------------------------------------------------------------------------------")
     dic = {}
     n = int(input("Enter the number of different type products present inside the cargo:="))
     print("=========================================================================================")
     for i in range(n):
          Name = input("Enter the Name of the product:=")
          Quantity = float(input("Enter the amount of product present in the cargo(In Tonnes):="))
          dic[Name] = Quantity
          print("=========================================================================================")
     print("-----------------------------------------------------------------------------------------")

# Transport 
     I = eval(input("To nations the products need to be supplied:="))                                    
     print("-----------------------------------------------------------------------------------------")

# Management
     lc = {}                                                                                            
     rc = {}
     cc = {}
     for i in dic:
          if (i == 'Crude Oil' or i == 'CNG' or i == 'PNG' or i == 'LPG' or i == 'Olive oil' or
              i == 'Coconut oil' or i == 'Canola oil' or i == 'Avocado oil' or i == 'Peanut oil' or
              i == 'Sesame oil' or i == 'Safflower oil' or i == 'Grapeseed oil'):
               lc[i] = dic[i]
          elif (i == 'Coal' or i == 'Wood' or i == 'Coke' or i == 'Uranium' or i == 'Briquettes' or
                i == 'Iron ore' or i == 'Sulphur' or i == 'Unrosted iron pyrite' or i == 'Mica' or i == 'Gold' or
                i == 'Silver' or i == 'Diamond' or i == 'Copper' or i == 'Quartz' or i == 'Gypsum' or i == 'Florite'
                or i == 'Lead' or i == 'Zinc' or i == 'Tungsten' or i == 'Feldspar' or i == 'Magnesium'):
               rc[i] = dic[i]
          elif (i == 'Meat' or i == 'Seafood' or i == 'Sauces' or i == 'Salad Dressings' or i == 'Frozen Foods' or
                i == 'Dairy' or i == 'Cereals' or i == 'Fruit' or i == 'Vegetables' or
                i == 'Electrical appliences' or i == 'Machines' or i == 'Medicine'):
               cc[i] = dic[i]

# Storage
     cur = con.cursor()                                                                                   
     Q1 = "select Name from liquidcargo"
     cur.execute(Q1)
     d1 = cur.fetchall()
     for i in d1:
          for j in lc:
               J = (j,)
               n = lc[j]
               if i == J:
                    q = "update liquidcargo set Quantity = Quantity - {} where Name = '{}'".format(n,j)
                    cur.execute(q)
                    con.commit()
                              
     Q2 = "select Name from rawcargo"   
     cur.execute(Q2)
     d2 = cur.fetchall()
     for i in d2:
          for j in rc:
               J = (j,)
               n = rc[j]
               if i == J:
                    q = "update rawcargo set Quantity = Quantity - {} where Name = '{}'".format(n,j)
                    cur.execute(q)
                    con.commit()

     Q3 = "select Name from containercargo"
     cur.execute(Q3)
     d3 = cur.fetchall()
     for i in d3:
          for j in cc:
               J = (j,)
               n = cc[j]
               if i == J:
                    q = "update containercargo set Quantity = Quantity - {} where Name = '{}'".format(n,j)
                    cur.execute(q)
                    con.commit()

# Radar
def Radar():
     print("-----------------------------------------------------------------------------------------")
     cur = con.cursor()
     cur.execute("use portmanagement")
     cur.execute("create table Radar(\n\
ShipNo int primary key,\n\
Distance int,\n\
Direction varchar(2),\n\
Speed int,\n\
Trade char(6))")
     n = int(input("Enter the Number of ships you want to locate:="))
     print("=========================================================================================")
     print("(ShipNo,Distance,Direction,Speed,Trade)")
     for i in range(n):
          sn = random.randint(100,999)
          dic = ['N','S','E','W','NE','NW','SE','SW']
          d = random.choice(dic)
          dis = random.randint(1,1000)
          s = random.randint(0,35)
          T = ['Import','Export']
          t = random.choice(T)
          q = "insert into radar values({},{},'{}',{},'{}')".format(sn,dis,d,s,t)
          cur.execute(q)
     q = "select * from radar"
     cur.execute(q)
     data = cur.fetchall()
     for i in data:
          print(i)
     print("-----------------------------------------------------------------------------------------")
     ch = input("Do you want to check the Time would take for ships coming at specific distances(Yes/No):=")
     if ch == 'yes' or ch == 'Yes' or ch == 'YES':
          print("=========================================================================================")
          d1 = int(input("Enter the Minimum distance:="))
          d2 = int(input("Enter the Maximum distance:="))
          print("=========================================================================================")
          print("(ShipNo,Distance,Speed,Time)")
          q = "select shipno,distance,speed,distance/speed as Time from radar where Distance > {} and Distance < {} and Trade = 'Import'".format(d1,d2)
          cur.execute(q)
          d = cur.fetchall()
          for i in d:
               print(i)
          print("=========================================================================================")
          print("-----------------------------------------------------------------------------------------")
          Q = "drop table radar"
          cur.execute(Q)
          print("Radar is been deleted")
     else:
          print("-----------------------------------------------------------------------------------------")
          Q = "drop table radar"
          cur.execute(Q)
          print("Radar is been deleted")

# Main Code 
while True:               
     print("-----------------------------------------------------------------------------------------")
     ch = int(input("1. Signin \n2. Login \nEnter your choice:="))

     if ch == 1:
          Signin()
     elif ch == 2:
          N = Login()
          while True:
               if N == True:
                    print("-----------------------------------------------------------------------------------------")
                    print("#####Port Management#####")
                    print("1 : Import")
                    print("2 : Export")
                    print("3 : Radar")
                    print("4 : Exit")
                    c = int(input("Enter your choice:="))

                    if c == 1:
                         Import()
                    elif c == 2:
                         print("-----------------------------------------------------------------------------------------")
                         Export()
                    elif c == 3:
                         Radar()
                    elif c == 4:
                         break
                         print("-----------------------------------------------------------------------------------------")
                    else:
                         print("Please enter the right choice")

     else:
          print("Invalide choice")