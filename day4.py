card = input("Card inserted? (Yes/No): ")
if card.lower() == "yes":
    pin = input("Pin Correct? (Yes/NO): ")
    if pin.lower() == "yes":
          balance = int(input("Enter balance: "))
          withdraw = int(input("Enter withdrawal amount: "))
          
          if balance >=withdraw:
              print("Transaction Successful")
          else:
              print("Insufficient Balance")
    else:
         print("Incorrect Pin")
else:
     print("Insert Card First")        
                     

user_membership_type = input("gold/silver/normal?, :")
order_amount = int(input("Enter the amount"))
distance_in_km = int(input("Distance in km?"))

if user_membership_type == "gold":
    if order_amount >=500:
        print("Free Delivery")
    else:
         print("Delivery charge = 50")
elif user_membership_type == ("silver"):
    if order_amount >=1000:
         print("Free delivery")
    elif distance_in_km >=10:
        print("delivery charge = 100")
    else:
        print("Delivery charge = 60")
else:
    if order_amount >=2000:
        print("Free Delivery")
    else:
        print("Delivery charge = 150")
    


        
     
 
    