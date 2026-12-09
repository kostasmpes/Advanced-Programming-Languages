
#ΚΩΝΣΤΑΝΤΙΝΟΣ ΜΑΥΡΟΔΗΣ (3212016107)

var = input('sumpiesmenh dwse sumbolosira : ')

print('i aposumpiesh einai :')
  
for i in range(len(var)): # επαληψη μεχρι το τελευταιο στοιχειο της συμβολοσειρας
  if (var[i] == '1'):     # αν το 1 στοιχειο ειναι 1 αυξανει το i κατα ενα 
    i = i +1
    for j in range(0):    # και εκτυπωνει το επωμενο στοιχειο 1 φορα
     print(var[i])
    continue
  elif  (var[i] == '2'): # αλλιως αν ειναι  2 εκτυπωνει το επωμενο στοιχειο  2 φορες 
   i = i+1
   for j in range(1):  
    print(var[i])
   
  elif (var[i] == '3'):  # αλλιως αν ειναι 3 
   i = i +1              # αυξανει το i κατα 1 δλδ πηγαινει στο επωμενο στοιχειο
   for j in range(2):    # εκτυπωνει το στοιχειο αυτο 2 φορες 
     print(var[i])
    
  elif (var[i] == '4'):  #αυτο γινεται οσο βρισκει απο 1 εως 9
   i = i +1
   for j in range(3):
     print(var[i])
   
  elif (var[i] == '5'):
   i = i +1
   for j in range(4):
     print(var[i])
     
  elif (var[i] == '6'):
   i = i +1
   for j in range(5):
     print(var[i])
     
  elif (var[i] == '7'):
   i = i +1
   for j in range(6):
     print(var[i])
     
  elif (var[i] == '8'):
   i = i +1
   for j in range(7):
     print(var[i])
     
  elif (var[i] == '9'):
   i = i +1
   for j in range(8):
     print(var[i])
   
  else:           #αλλιως αν δεν ειναι απο 1 εως 9 εκτυπωνει το αντοιστοιχο στοιχειο μονο μια φορα 
    print(var[i])
    
