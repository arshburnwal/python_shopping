itm_name=['Smartphone','Toothbrush','Sunscreen']
itm_id=[101,102,103]
itm_price=[15000,20,300]
itm_stock=[10,25,15]
spassword='Seller@2010'
print('='*42)
print("               SHOPPING PROGRAM")
print('='*42)
print()
cnt='y'
while cnt=='y':
    print("1. Seller\n2. Buyer\n3. Exit")
    choice=input("Enter Choice (1-3): ")
    if choice=='1':
        password=input("Enter Password: ")
        if password==spassword:
            print("\nWelcome Seller!")
            while True:
                print("\n1. Restock Items\n2. Add New Item\n3. Delete Existing Item\n4. View Inventory\n5. Main Menu")
                schoice=input("Enter your choice (1-5): ")
                if schoice=='1':
                    print("\nWelcome to Restock Menu!\nChoose item to restock:")
                    while True:
                        for i in range(len(itm_id)):
                            print(itm_id[i],itm_name[i])
                        raw_id=input("Enter Item ID to restock, 0 to exit: ").strip()
                        if raw_id.isdigit():
                            raw_id=int(raw_id)
                            if raw_id in itm_id:
                                index=itm_id.index(raw_id)
                                add_stock=input("Enter Quantity: ").strip()
                                if add_stock.isdigit():
                                    add_stock=int(add_stock)
                                    if add_stock > 0:
                                        itm_stock[index]+=add_stock
                                        print(f"\nNew stock of {itm_name[index]}: {itm_stock[index]}\n")
                                    else:
                                        print("Invalid Quantity!")
                                else:
                                    print("Invalid Quantity!")
                            elif raw_id==0:
                                break
                            else:
                                print("Invalid Choice!")
                        else:
                            print("Enter a valid numeric ID!")
                elif schoice=='2':
                    name=input("\nEnter Item Name: ").strip().capitalize()
                    if name not in itm_name and name!="":
                        qty=input("Enter Quantity: ").strip()
                        if qty.isdigit():
                            qty=int(qty)
                            if qty > 0:
                                price=input("Enter item price: ").strip()
                                if price.isdigit():
                                    price=int(price)
                                    if price > 0:
                                        if len(itm_id)>0:
                                            rnd=max(itm_id)+1
                                        else:
                                            rnd=101
                                        itm_id.append(rnd)
                                        itm_name.append(name)
                                        itm_price.append(price)
                                        itm_stock.append(qty)
                                        print(f"\n{qty} x {name} added to inventory successfully!")
                                    else:
                                        print("Invalid Price!")
                                else:
                                    print("Enter a valid numeric price!")
                            else:
                                print("Invalid Quantity!")
                        else:
                            print("Enter a valid numeric quantity!")
                    elif name=="":
                        print("Invalid Name!")
                    else:
                        print(f"\n{name} already in inventory! Use restock items!")
                elif schoice=='3':
                    print(f"\n{'Item ID':<12}{'Item Name':<18}{'Item Price':<15}{'Stock':<10}")
                    for i in range(len(itm_id)):
                        print(f"{itm_id[i]:<12}{itm_name[i]:<18}{itm_price[i]:<15}{itm_stock[i]:<10}")
                    while True:
                        did=input("\nEnter Item ID of the Item to be deleted: ").strip()
                        if did.isdigit():
                            did=int(did)
                            if did in itm_id:
                                index=itm_id.index(did)
                                tname=itm_name[index]
                                itm_id.pop(index)
                                itm_name.pop(index)
                                itm_price.pop(index)
                                itm_stock.pop(index)
                                print(f"{tname} removed from Inventory successfully!")
                                break
                            else:
                                print("Invalid ID!")
                        else:
                            print("Enter a valid numeric ID!")
                elif schoice=='4':
                    print("\nCurrent Inventory:")
                    print(f"{'Item ID':<12}{'Item Name':<18}{'Item Price':<15}{'Stock':<10}")
                    for i in range(len(itm_id)):
                        print(f"{itm_id[i]:<12}{itm_name[i]:<18}{itm_price[i]:<15}{itm_stock[i]:<10}")
                elif schoice=='5':
                    print('\nGoing back to Main Menu...\n')
                    break
                else:
                    print("Invalid Choice!")
        else:
            print("Wrong Password! Access Denied.\n")
    elif choice=='2':
        print("\nWelcome Buyer!")
        bill=0
        fbuy_amt=[0]*len(itm_id)
        while True:
            print("\nChoose Item to purchase:")
            print(f"{'Item ID':<12}{'Item Name':<18}{'Item Price':<15}{'Stock':<10}")
            for i in range(len(itm_id)):
                print(f"{itm_id[i]:<12}{itm_name[i]:<18}{itm_price[i]:<15}{itm_stock[i]:<10}")
            raw_id=input("\nEnter Item ID to buy, '1' to confirm, '0' to cancel the session: ").strip()
            if raw_id.isdigit():
                raw_id=int(raw_id)
                if raw_id in itm_id:
                    index=itm_id.index(raw_id)
                    rbuy_amt=input(f"Enter Quantity of {itm_name[index]} to buy: ").strip()
                    if rbuy_amt.isdigit():
                        rbuy_amt=int(rbuy_amt)
                        if 0 < rbuy_amt <= itm_stock[index]:
                            itm_stock[index]-=rbuy_amt
                            bill+=itm_price[index]*rbuy_amt
                            fbuy_amt[index]+=rbuy_amt
                            print(f"{rbuy_amt} x {itm_name[index]} added to your cart!")
                        elif rbuy_amt<=0:
                            print("Invalid Quantity!")
                        else:
                            print("Insufficient Stock!")
                    else:
                        print("Enter a valid numeric quantity!")
                elif raw_id==0:
                    for i in range(len(itm_id)):
                        itm_stock[i]+=fbuy_amt[i]
                    break
                elif raw_id==1:
                    if sum(fbuy_amt)>0:
                        print("Itemised Bill: ")
                        for i in range(len(itm_id)):
                            if fbuy_amt[i]>0:
                                subtotal=fbuy_amt[i]*itm_price[i]
                                print(f"{itm_name[i]} : {fbuy_amt[i]} x {itm_price[i]} = {subtotal}")
                        print(f"Final Bill: {bill}\n")
                        break
                    else:
                        print("No Items bought this session to confirm!\n")
                else:
                    print("Invalid Choice!")
            else:
                print("Enter a valid numeric ID!")
    elif choice=='3':
        print()
        print('*'*42)
        print("                 Goodbye!")
        print('*'*42)
        cnt='n'
    else:
        print("\nInvalid Choice!")
