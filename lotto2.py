import numpy as np
import random
#kod sa Numpy
#broj nekih loto tiketa sa po 7 nacumicnih razlicitih brojeva od 1 do 100:
num_tickets=int(input("unesite koliko tiketa zelite: "))
numbers_per_ticket=7   #ukupno brojeva u 1 tiketu
tickets=[]   #niz ukupnih tiketa
for _ in range(num_tickets):  # za svaki niz tiketa od 0 do num_tickets
    ticket=np.random.choice(range(1,100),size=numbers_per_ticket,replace=False)
#jedan niz           ||                                  ||             ||
# niz sa brojevima od 1 do 100 koji se ne ponavljaju     ||             ||
                                    # velicina niza (7 brojeva)         ||
                                                                #nema duplih nizova
    tickets.append(ticket) #dodaj 1 gotov niz tiketa u niz sa ukupnim tiketima
print(tickets)
