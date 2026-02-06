list1 = ["Hello ", "take "]
list2 = ["Dear", "Sir"]
list3 =[]
for i in list1:
    for j in list2:
        if list1[i]==list2[j]:
            list3.append(i+j)

print(list3)
    
