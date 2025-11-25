item1price =10.0
item2price =25.5
item3price =5.0
budget = 50.0  
total = item1price + item2price + item3price
print(total)
if total <= budget:
        print("ok, Good deal")  
        print(budget - total)   
else:
        print ("no money")
        print (total - budget)