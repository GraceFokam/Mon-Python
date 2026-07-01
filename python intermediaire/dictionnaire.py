
mots = ["orange","banane","orange","papaye","ananas","orange","ananas"]

Dictionary = {}

for mot in mots:

 if mot in Dictionary:

       Dictionary[mot] += 1
 else:
   
       Dictionary[mot] = 1
unique = set(mots)  

print( "dictionnaire", Dictionary)
print("mots uniques" , unique)