print("Select your ride")
print("1. Bike")
print("2. Car")
ride=int(input("please enter the ride you choose"))
if ride==1 :
    print("You have chosen bike ,please selct What kind of bike you want")
    print("1. Motor Bike")
    print("2. Scooter")

    choice1=int(input("Please enter the type of bike you want"))
    if choice1==1 :
     print('your ride is a motor bike')    
    else:
     print('your ride is a scooter')
elif ride==2 :
    print("You have chosen Car ,please selct What kind of Car you want")
    print("1. SUV")
    print("2. Super car")

    choice2=int(input("Please enter the type of car you want"))
    if choice2==1 :
     print('your ride is a SUV')    
    else:
     print('your ride is a Supercar')

else:
  print("Wrong choice")
     

 