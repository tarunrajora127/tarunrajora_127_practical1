a=500
b=350
c=800
d=1200
base_fee=0
parking_fee=0
discount=0
print("choose from student(1) or faculty(2)")
print("1. student      2. faculty")
choice1=int(input("enter your choice: "))
if choice1 ==1:
    print("choose from the following options:")
    print("1.UNDERGRADUATE      2.POSTGRADUATE")
    choice2=int(input("enter your choice: "))
    if choice2 ==1:
        cgpa=float(input("enter your CGPA in float format only: "))
        if cgpa>=8.5:
                base_fee=a
                discount=(0.2*a)
        elif cgpa>=7.5 and cgpa<8.5:
                base_fee=a
                discount=(0.1*a)
        elif cgpa<7.5:
                base_fee=a 
                discount=0   
    elif choice2 ==2:
        cgpa=float(input("enter your CGPA in float format only: "))
        
        if cgpa>=8.5:
               base_fee=b
               discount=(b*0.2)
        elif cgpa>=7.5 and cgpa<8.5:
                base_fee=b
                discount=(0.1*b)
        elif cgpa<7.5:
                base_fee=b
                discount=0
    else:
        print("enter valid choice")
        exit()              
elif choice1 ==2:
    print("choose from the following options: ")
    print("1.RESIDENT  FACULTY      2.GUEST FACULTY")
    choice3=int(input("enter your choice: "))
    if choice3 ==1:
        experience=int(input("enter your experience in years: "))
        if experience>10:
            base_fee=c
            discount=(0.15*c)
        elif experience<=10:
            base_fee=c
            discount=0
    elif choice3 ==2:
        experience=int(input("enter your experience in years: "))
        if experience>10:
            base_fee=d-(0.15*d)
        elif experience<=10:
            base_fee=d
    else:
        print("enter valid choice")
        exit()        
else:
    print("enter valid choice")
    exit()    


#for parking facility
if (base_fee>0):
    two=200         #two wheelers fee
    four=600        #four wheelers fee 
    peak_hour_charge=150
    print( "USING PARKING FACILITY OR NOT?")
    print(    "1.YES            2.NO")
    choice4=int(input("enter your choice from 1 or 2: "))
    if choice4 !=1 and choice4 !=2:
       print("    Enter valid choice")
    elif choice4 ==1:
      print("     choose from the following options: ")
      print("    1.TWO WHEELER             2.FOUR WHEELER")
      choice5=int(input("enter your choice from 1 or 2: "))
      if choice5 ==1:
        parking_fee=two
      elif choice5 ==2 and choice1==1:
        parking_fee=four+peak_hour_charge
      elif choice5 ==2 and choice1==2:
        parking_fee=four
    elif choice4==2:
       parking_fee=0               


# bill consumption
service_charge1=50
service_charge2=100
service_charge3=150
service_charge4=250
if(parking_fee==0 or parking_fee>0) and (base_fee>0):
    unit=int(input("enter the number of units consumed: "))
    if unit>0 and unit<=100:
        bill=unit*3+service_charge1
    elif unit>100 and unit<=300:
        unit-=100
        bill=unit*5+300+service_charge2+service_charge1
    elif unit>300 and unit<=500:
        unit-=300
        bill=unit*7.50+service_charge3+1000+300+service_charge2+service_charge1
    elif unit>500:
        unit-=500
        bill=unit*10+service_charge4+1500+300+1000+service_charge3+service_charge2+service_charge1
    else:
        print("enter valid unit")  
print(                    "YOUR MONTHLY CHARGES"    )            
print(        "Hostel  basefee is:             ",base_fee)
print(        "Discount is:                   -",discount)
print(        "Parking fee is:                 ",parking_fee)
print(        "Bill is:                        ",bill)
print(        "Total amount to be paid is:     ",base_fee+parking_fee+bill-discount)                 