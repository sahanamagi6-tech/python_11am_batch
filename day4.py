# total_amount = int(input("Enter total amount:"))
# if total_amount > 1000:
#     GST = total_amount * 0.18
#     final_amount = total_amount + GST
#     print("Tax applied:", GST)
#     print("Final amount to pay:", final_amount)
# else:
#     print("No GST applied")
#     print("Total amount:", total_amount)



# himalayan = int(input("Enter Speed:"))
# mud = int(input("Enter Speed:"))
# highway = int(input("Enter Speed:"))
# average = (himalayan + mud + highway) / 3
# if average > 60 :
#     print("Bike eligible for ralley")
# else:
#     print("Bike not eligible for ralley")


shirt = int(input("Enter total cost of shirt:"))
pant = int(input("Enter total cost of pant:"))
if shirt > 1000 and pant >2000:
    discount = (shirt+pant) * 0.2
    total_amount = (shirt+pant) - discount
    print("Discount applied and Oachers free")
    print("Total amount to pay:",total_amount)
else:
    print("No discount and no oachers")
    print("Final amount:", shirt+pant)