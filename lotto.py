
import random
#broj nekih loto tiketa sa po 7 nacumicnih razlicitih brojeva od 1 do 100:
num_tickets=int(input("unesite koliko tiketa zelite: "))
numbers_per_ticket=7   #ukupno brojeva u 1 tiketu
tickets=[]   #niz ukupnih tiketa
for _ in range(num_tickets):   # za svaki niz tiketa od 0 do num_tickets
    ticket=[]  #napravi 1 tiket
    for _ in range(numbers_per_ticket):   #za svaki broj od 7 brojeva na 1 tiketu
        random_number=random.randint(1,100)   #izaberi random broj od 1 do 100
        if random_number in ticket:
            continue
        ticket.append(random_number)   #dodaj 7 random brojeva u 1 tiket
    tickets.append(ticket)  #dodaj 1 gotov niz tiketa u niz sa ukupnim tiketima
print(tickets)
