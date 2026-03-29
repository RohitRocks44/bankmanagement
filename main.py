import json
import random   #to create unpredictable values.
import string 
from pathlib import Path   #Path makes it easy and clean to work with files and folders


class Bank:
    database = 'data.json'
    data = []  #stores data as list

    try:
      if Path(database).exists():
        with open(database) as fs:
           data = json.loads(fs.read())
      else:
         print("no such file exists")     

    except Exception as err:
      print(f"an exception occured as {err}") 

    @staticmethod  #It helps you organize code better
    def update ():
        with open(Bank.database,'w') as fs:
           fs.write(json.dumps(Bank.data))
           
    @staticmethod
    def accountgenrate():
       alpha = random.choices(string.ascii_letters,k=3)
       num=random.choices(string.digits,k=3)
       spchar=random.choices("!@#$%^$*",k=1)
       id=alpha + num + spchar
       random.shuffle(id)
       return "".join(id)
    
     
    def Createaccount(self):
        info={
           "name": input("Tell ur name:"),    #dictionary stores data as key → value pairs
           "age" : int(input("tell ur age:")),
           "email" : input("tell ur email:"),
           "pin" : int(input("tell ur pin:")),
           "accountno.": Bank.accountgenrate(),
           "balance" : 0

        }
        
        if info['age'] < 18 or len(str(info['pin'])) !=4:
           print("sorry u cannot create account")
        else:
           print("account has been created successfully") 
           for i in info:
              print(f"{i}:{info[i]}")
           print("please note down your account number") 
           
           Bank.data.append(info)

           Bank.update()    


    
    def withdrawmoney(self):
        accnumber=input("pls tell ur account number")
        pin=int(input("please tell your pin as well"))

        userdata = [i for i in Bank.data if i['accountno.']== accnumber and i['pin']==pin]

        if userdata == False:
           print("sorry no data found")
        else:
           amount= int(input("how much you want to withdraw"))   
           if userdata[0]['balance'] < amount:
              print("sorry u dont have that much money")
           else:
              userdata[0]['balance'] -= amount
              Bank.update()
              print("amount withdrawn successfully")
        print(Bank.data)
       
    def depositmoney(self):
        accnumber=input("pls tell ur account number")
        pin=int(input("please tell your pin as well"))

        userdata = [i for i in Bank.data if i['accountno.']== accnumber and i['pin']==pin]

        if userdata == False:
           print("sorry no data found")
        else:
           amount= int(input("how much you want to deposit"))   
           if amount > 10000 or amount < 0:
              print("sorry the amount is too much you can deposit below 10000")  
           else:
              userdata[0]['balance']+= amount
              Bank.update()
              print("amount deposited successfully")
        print(Bank.data)

    def showdetails(self):
       accnumber=input("pls tell ur account number")
       pin=int(input("please tell your pin as well"))
       userdata = [i for i in Bank.data if i['accountno.']== accnumber and i['pin']==pin]
       print(userdata)



user= Bank()   #creates an object (instance) of the class. 

print("press 1 for creating an account")
print("press 2 for depositing money in the bank")
print("press 3 for withdrawing the money")
print("press 4 for details")
#print("press 5 for updating the details")
#print("press 6 for deleting your account")

#check = int(input("tell ur response:"))
try:
    check = int(input("Tell your response: "))
except ValueError:
    print("Invalid input! Please enter a number.")

if check == 1:
    user.Createaccount()

if check == 2:
   user.depositmoney() 

if check == 3:
   user.withdrawmoney()   

if check == 4:
   user.showdetails()  

  