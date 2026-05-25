"""Solved problem according to complete the following steps:
Create a set called colors with the values "red", "green", "blue"
Print the set
Add "yellow" to the set using add()
Remove "green" from the set using discard()
Print the number of items using len()"""
set={"red", "green", "blue"}
print(set)
set.add("yellow")
print(set)
set.discard("green")
print(len(set))

#Set
"""set={'apple','banan','cherry'}
print(set)
#Set Donot allow duplicate
#The True and 1 is consider one element in set
set={'apple','banan','cherry','apple',True,1}
#len of set
print(len(set))"""

#Constructor
"""myset=set(('apple','banan','cherry','apple',True,))#Double round bracket use for this 
print(myset)"""

#loop 
"""set={'apple','banan','cherry','apple',True,}
for x in set:
    print(x)
print('banan' in set)"""

#Add element in set
"""set={'apple','banan','cherry','apple',True,}
set2={'watermelon',3,True,8}
set.add('orange')
#Add element of second set in pre set
set.update(set2)
#We can also list,tuple in set
list=[8,0,6,8]
set.update(list)
print(set)"""

#Delet element from set
"""set={'apple','banan','cherry','apple',True,}
set.remove('apple')
print(set)"""

#Pop(You can use pop but it remove random elemnet)
#What element is remove you can check
"""set={'apple','banan','cherry','apple',True,}
x=set.pop()
print(x)
print(set)"""
#For complete delete used del fun"""

#Join set
#Union
"""set={'apple','banan','cherry','apple',True,}
set2={4,7,4,6,1}
set3=set.union(set2)#We can join also multiple set like set.union(set2,set3,set4)
#We can also join list,tuple in set
#intersection
set4=set.intersection(set2)
print(set3)
print(set4)
#Difference
set5=set.difference(set2)
print(set5)
#Symmertic Difference=Element show that are not in both set"""

#Frozen Set
"""x = frozenset({"apple", "banana", "cherry"})
print(x)
print(type(x))"""

#Set Method
"""set={"apple", "banana", "cherry"}
set.add('mango')
set.copy()
#set.clear()
print(set)"""