#liste_nombre=[x**3 for x in range(1,20) if x%3==0]
#print(liste_nombre)

liste_nombre=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]

for x in liste_nombre:
    if x%3==0:
      liste_nombre= int(x**3)
   
      print(liste_nombre)
