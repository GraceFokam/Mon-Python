number_a= input("entrez un nombre ")
number_b= input("entrez deuxieme nombre ")

try:
    resultat = int (number_a) / int (number_b)
    print(resultat)
except ZeroDivisionError:
    print("Error: Division par zero!")
except ValueError:
    print("Error: Entrez un nombre numerique")