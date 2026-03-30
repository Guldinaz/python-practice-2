#D1
name=input("Enter customer name:")
subtotal=0
items_count=0
while True:
    item=input("Enter item name (or 'done' to finish): ")
    if item=="done":
        break
    else:
        price=float(input("Enter price:"))
    subtotal=subtotal+price
    items_count+=1
print("Customer:", name.upper())
print("Items:",items_count)
print("Subtotal:", subtotal,"KZT")

#D2
hour=int(input("Enter current hour (0-23):"))
if hour>=6 and hour<12:
    time_period="Morning discount"
    discount=subtotal*0.1
elif hour>=12 and hour<17:
    time_period="No discount"
    discount=subtotal*0
elif hour>=17 and hour<22:
    time_period="Evening discount"
    discount=subtotal*0.05
else:
    print("Cafe is closed")
    exist()
total1= subtotal-discount
tip=total1*0.1
total=total1+tip
print()
print("-"*30)
print("Time period:",time_period)
print("Discount:", discount,"KZT")
print("Tip(10%):",tip,"KZT")
print("Total:", total, "KZT")
print("-"*30)


#D3
print("Name uppercase:", name.upper())
print("Name lowercase:", name.lower())
print("Name length:",len(name))
if  name[0].upper() == 'A' or name[0].upper() == 'S':
    print("VIP customer")
else:
    print("Regular customer")
    


