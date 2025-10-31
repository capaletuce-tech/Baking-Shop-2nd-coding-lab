muffin=5.95
king_cake_slice=4.95
croissant=3.95
scone=3.75
total=0.0
ordering=True
print("Boudreaux & Thibodeaux's Bakery")
print("-------------------------------")
while ordering:

    print("\n Menu:")
    print("1. Muffin - $5.95")
    print("2. King Cake Slice - 4.95")
    print("3. Croissant - 3.95")
    print("4. Scone - 3.75")
    choice=input("What would you like to order? Please enter an appropiate number.")
    if choice == "1":
        quantity=int(input("how many Muffins would you like?"))
        total+=5.95*quantity
        print(f"Added {quantity} Muffin(s) to your order.")
    elif choice == "2":
         quantity=int(input("how many King Cake Slices would you like?"))
         total+=4.95*quantity
         print(f"Added {quantity} Slice(s) to your order.")
    elif choice == "3":
        quantity=int(input("how many Croissants would you like?"))
        total+=3.95*quantity
        print(f"Added {quantity} Croissant(s) to your order.")
    elif choice == "4":
        quantity=int(input("how many Scones would you like?"))
        total+=3.75*quantity
        print(f"Added {quantity} Scone(s) to your order.")
    else:
        print("Invalid input. Please select an appropiate number.")
    again=input("Would you like anything else today?(yes/no):").lower()
    if again != "yes":
        ordering=False


#calculate tax 
tax_rate=0.0945
tax=total*tax_rate
final_price=total+tax
print("\n---- Your Order ----")
print(f"Your Total is: ${final_price:.2f}")
       


        

        

    
    
