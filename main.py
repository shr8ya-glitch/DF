m=input("did you have medical cause : Y or N")
a=int(input("Enter the attendance"))

if m=='Y':
    print ("You are allowed")
else:
    if a>75:
        print("allowed")
    else:
        print("Not allowed")

u=int(input("Enter the units"))
if u<50:
    a=u*2.60
    print("amount=",a)
elif u>100:
    a=u*10
    print("amount =",a)

print("choose a ride")
print("1.Expensive")
print("2.Regular")
print("3.Rundown 50%")
ch=int(input("Enter 1, 2 or 3"))
if ch=='1':
    print("Buggatti or Mclaren")
if ch=='2':
    print("Toyota or Nissan")
if ch=='3':
    print("Beetle or Wagoneer")
