#import random numbers , date and csv file
import random
from datetime import datetime,date
import csv
gymfile="gymbook.csv"
gymfile2="gymrecord.csv"
# gym class information
classLimit={
              3003:{'name':'STRENGTH TRAINING','limit':10,'price':30.0},
              3004:{'name':'CARDIO','limit':10 ,'price':45.0},
              3005:{'name':'FLEXIBILITY','limit':10,'price':50.0}
            }

#function for booking availability
def book_availability(code,reservation_date,gymfile):
              class_info = classLimit[code]
              limit=class_info['limit']
              className=class_info['name']
              prices=class_info['price']
              booked_count=0
              rows=[]

              with open(gymfile,newline="") as file:
                reader = csv.DictReader(file)
                for row in reader:
                  rows.append(row)

                  if(int(row['code'])==code and row['date']==str(reservation_date) and row['status']=='booked'):
                    booked_count +=1
              if booked_count >= limit:
                print(f"{className} class is fully booked on {reservation_date}")
                return None , None ,None
              rows.append({
                'code':int(code),
                'class_name':className,
                'date':str(reservation_date),
                'status':'booked'
              })
              with open(gymfile,'w',newline='')as file:
                gymwrite=csv.DictWriter(file,fieldnames=['code','class_name','date','status'])
                gymwrite.writeheader()
                gymwrite.writerows(rows)
              print(f"Booking successfully confirmed for {className}")
             
              return prices,className,limit
#function for generation reservation id
def reservation_id(name,code):
           name_id = name.replace("","").upper()[:2]
           random_id=random.randint(100,999)
           return f"{name_id}-{random_id}-{code}"

#function for adding all the related information to csv file
def get_all_information(reservationID,prices,name,code,className,reservation_date,gymfile2):
   book_day=0
   rows=[]
   with open(gymfile2,newline="")as file:
      reader=csv.DictReader(file)
      for row in reader:
         rows.append(row)
         if(row['reservationID']==reservationID and row['date']==str(reservation_date) and 
            row['customer_name']==name  and int(row['code'])==code and row['class_name']==className 
            and float(row['total_payment'])==prices):
            book_day +=1
         
      rows.append({
         'reservationID': str(reservationID),
         'date' :str( reservation_date),
         'customer_name':name,
         'code':int(code),
         'class_name':className,
         'total_payment':f"{prices:.2f}"

      })
      with open(gymfile2,'w',newline='')as file:
       gymwrite=csv.DictWriter(file,fieldnames=['reservationID','date','customer_name','code','class_name',
       'total_payment'])
       gymwrite.writeheader()
       gymwrite.writerows(rows)
       print(f"Your reservation id is : {reservationID}")
      
ans='Y'
# system's  loop
while ans=='Y':
     
#select menu 
     print('='*30)
     print("WELCOME TO SmartServe Solutions Sdn Bhd")
     print('='*30)
     print("MENU")
     print("1.BOOK GYM CLASS")
     print("2.SEARCH ID")
     print("3.COUNT BOOKING")

     menu=int(input('Select the menu above:'))
#select gym class code
     if menu==1:
      print('='*30)
      print("GYM CLASS TYPE")
      print('='*30)
      print("#3003 : STRENGTH TRAINING")
      print("#3004 : CARDIO")
      print("#3005 : FLEXIBILITY")

      name=input("Enter your name (uppercase):")
      if name.isupper() and name.replace("","").isalpha:
       reservation=input("Enter reservation date (y-m-d):")
      else:
       print("Name must be in uppercase and no symbols")
       break
      try:
        reservation_date=datetime.strptime(reservation,"%Y-%m-%d").date()
        if reservation_date >= date.today():
         code = int(input("Select class code (eg:3003) :"))
         if code in classLimit:
           prices,className,limit=book_availability(code,reservation_date,gymfile)
           if prices is None:
              continue
           reservationID=reservation_id(name,code)
           get_all_information(reservationID,prices,name,code,className,reservation_date,gymfile2)
         else:
          print('invalid class code')
            
        else:
         print("Cannot book pass date")
         pass
         
      except ValueError:
       print("Invalid format")
       pass

#check reservation ID
     elif menu==2:
        reservationID=input("Enter reservation ID :")
        def get_reservation(reservationID):
              with open(gymfile2,"r") as file:
                for line in file:
                 data=line.strip().split(",")
                 if data[0]==reservationID:
                     print("RESERVATION INFORMATION")
                     print('='*30)
                     print("RESERVATION ID:",data[0])
                     print("NAME:",data[2])
                     print("DATE:",data[1])
                     print("CLASS CODE:",data[3])
                     print("CLASS NAME:",data[4])
                     print("TOTAL PAYMENT:","RM",data[5])
                     break
                else:
                  print("Reservation ID not found")
                  pass
                  return
        get_reservation(reservationID)

#Count the amount of bookings using specific date
     elif menu==3:
         reservationDate=input("Enter reservation date :")
         try:
          reservation_date=datetime.strptime(reservationDate,"%Y-%m-%d").date()
          if reservation_date <= date.today() or reservation_date >= date.today():
            def get_reservationDate(reservationDate):
               count=0
               with open(gymfile2,"r") as file:
                  for line in file:
                     data=line.strip().split(",")
                     if data[1]==reservationDate:
                        count+=1
               print(f"Total reservations on ({reservationDate}) :{count}")
               return        
            get_reservationDate(reservationDate) 
         except ValueError:
          print("Invalid format")
          pass
     else:
      print("Invalid menu")
      pass
        
#stop looping
     print('='*30)
     ans=input("Do you want to continue?(Y/N):").upper()
     if ans=='N':
      print('Thank you for using SmartServe Solutions Sdn Bhd !')
      break


