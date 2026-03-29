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
print(ratings[0][0])  #dobijamo 5 (Toma, LOTR)

#najpopularniji film na osnovu ukupnog ratings:
movie_ratings_sum=np.sum(ratings,axis=0)
#pravi ukupan rejting ali za svaku kolonu tj.svaki film (axis =0)
print(movie_ratings_sum)

most_liked_movie_index=np.argmax(movie_ratings_sum) #vraca najveci index(kolonu)za film
print(f"Movie with most likes: {movies[most_liked_movie_index]}, it's rating is: "
      f"{movie_ratings_sum[most_liked_movie_index]}")

#pravimo pie chart zasve rejtinge filmova:
plt.pie(movie_ratings_sum,labels=movies,autopct="%1.1f%%",startangle=90,
colors=plt.cm.Paired.colors) #autopct je format za decimalni prikaz(primer 1 decimala)
plt.show()

