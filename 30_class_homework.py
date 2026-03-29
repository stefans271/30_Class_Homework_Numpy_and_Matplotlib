import numpy as np
import matplotlib.pyplot as plt
#0-najmanje zvezdica za film
#5-najvise zvezdica za film

ratings=np.array([[5,4,0,0,3],  #0-Toma
                  [3,2,0,3,1],  #1-Petar
                  [5,1,3,3,2]]) #2-Marko
         #0      #1      #2
users=["Toma","Petar","Marko"]
          #0         #1          #2      #3     #4
movies=["LOTR","Harry Potter","Titanic","IT","Batman"]

ratings_monthly=np.array([
    [0, 1, 2, 2, 3], #"January"
    [4, 5, 0, 1, 1], #"February"
    [2, 3, 4, 5, 0], #"March"
    [3, 4, 5, 0, 1], #"April"
    [2, 3, 4, 5, 0], #"May"
    [1, 2, 3, 4, 5], #"June"
    [0, 5, 4, 3, 2], #"July"
    [1, 0, 5, 4, 3], #"August"
    [2, 1, 0, 5, 4], #"September"
    [3, 2, 1, 0, 5], #"October"
    [4, 3, 2, 1, 0], #"November"
    [5, 4, 3, 2, 1]]) #"December"

months = ["January", "February", "March", "April","May", "June",
"July", "August","September", "October", "November", "December"]

plt.figure(figsize=(20,7)) #pravimo figuru - chart sa velicinom prozora u inch-ima
for i,movie in enumerate(movies): #vraca nam index i ime filma istovremeno
    #print(i,movie)
    movie_ratings=ratings_monthly[:,i]  #ovo znaci da ce petlja preci preko svih
                     #redova u nizu i izvuci ocene za svaku kolonu(film) posebno
    # print(movie_ratings)
    plt.plot(months,movie_ratings,marker="o",label=movie) #prikazujemo chart
plt.title("Movie Ratings over the year")
plt.xlabel("Month")
plt.ylabel("Ratings")
plt.xticks(rotation=45)  #rotacija teksta na x-osi za 45 stepeni
plt.legend()  #napravi legendu u chartu
plt.tight_layout() #rasiri dijagram do max.kraja layouta
plt.show()