nombre=[1,2,3,4,5,6,7,8,9,10]
nombre_paire=[]

with open ("nombre.tx", "w") as fichier :
    for x in range(1, 11):
      fichier.write("f:nombre")


with open ("nombre.tx", "r" ) as fichier :
  for x in nombre:
    if x%2==0:
      nombre_paire = int(x)
      print(nombre_paire)
