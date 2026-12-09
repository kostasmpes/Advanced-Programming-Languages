
#ΚΩΝΣΤΑΝΤΙΝΟΣ ΜΑΥΡΟΔΗΣ (3212016107)

print('                   KINO  \n\n')

a = int(input('epelexe me posa noumera theleis na paixeis 1-12 : ')) # επιλεξει με ποσα νουμερα θελει να παιξει 

while (a < 1 or a > 12): # οσο ειναι <1 η > 12 του ξανα ζητα να δωσει νουμερο 
	a = int(input('\nepelexe me posa noumera thes na paixeis 1-12 : '))

list_paixti = [] # δημιουργια λιστας 

for i in range(a): # επαναληψη για να δωσει αριθμο απο 1-80 αναλογα με το ποσα νουμερα επιλεξε να παιξει
 b = int(input('epelexe noumera apo [1-80] :'))
 list_paixti.append(b) # kathe fora pou bazw enan arithmo ton prosuetei sthn list_paixti
 
 while ( b < 1  or b > 80): # αν ειναι διαφορετικο απο 1-80 ξανα ζητα να δωσει 
  b = int(input('lathos xana dwse [1-80] : '))
  continue

print('oi arithmoi pou epelexes einai :',list_paixti)

print('epelexes :',a ,'aritous')

c = int(input('epelexe to poso pou epithimeis :'))

while ((c < 1 or c > 2) and (c != 5  and c !=10) ):# οσο το ποσο που επιλεγει ειναι διαφορετικο απο το ζητουμενο ξανα ζητα να επιλεξει ποσο 
  c = int(input('epelexe poso pouepithimeis : '))


print('to poso pou epelexes gia thn klirosi einai',c,'euro')

print('\n oi arithmoi pou klirothikan einai :')


import random  

list_arithmoi = []

for j in range(20):  #επαλαψη για εμφανισει 20 τυχαιων αριθμων απο 1-20
   number = int(random.randint(1,20)) #ελενχει αν δεν υπαεχει ο αριθμος στην λιστα τοτε το προσθετει 
   if number not in list_arithmoi:    
     list_arithmoi.append(number) #προσθετει το καθε αριθμο στην λιστα που εχουμε κανει 
  
print (list_arithmoi)

counter  = 0 # μετρητησ = 0 

for i in range(a): # επαναληψη για να ελεξγει αν οι αριθμοι στην list_paixti ειναι ιδιοι με την list_arithmoi τοτε αυξανει τον μετρητη κατα 1 
  for j in range(number):
    if list_paixti[i] == list_arithmoi[j]:
      counter = counter + 1
      


print('brikes',counter,'arithmous ')


kerdos = 0

t = ((0,0,0,0,0,0,0,0,0,0,0,0),(0,2.5),(0,1,5),(0 ,0, 2.5, 25),(0 ,0, 1, 4 ,100),(0 ,0 ,0 ,2 ,20, 450),(0, 0 ,0 ,1 ,7 ,50 ,1600),(0 ,0 ,0, 1, 3 ,20 ,100, 5000),(0 ,0, 0, 0 ,2 ,10, 50 ,1000 ,15000),(0 ,0 ,0 ,0 ,1 ,5 ,25 ,200 ,4000 ,40000),(2 ,0 ,0, 0, 0, 2 ,20 ,80, 500 ,10000 ,100000),(2 ,0 ,0 ,0 ,0 ,1 ,10 ,50 ,250 ,1500 ,15000, 500000),(4 ,0, 0, 0, 0 ,0, 5, 25, 150 ,1000, 2500, 25000, 1000000)) # δημιουργια πινακα αποδοσεων 




kerdos = (t[a][counter]) * c # υπολογιζει το κερδοσ αναλογα με τους ποσους αριθμους επιασε και με το ποσο που επελεξε
print('to kerdos einai :',kerdos) # εκτυπωση κερδους 
