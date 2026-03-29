import numpy as np
import random
#primer bez Numpy biblioteke za pravljenje jednog random niza sa 3 niza unutar njega:
matrix_full=[[random.randint(1,100) for _ in range(3)] for _ in range(3)]
#jedan niz       ||                                ||                   ||
#niz koji sadrzi random brojeve od 1 do 100,       ||                   ||
                     #kolicina tih random brojeva jeste 3               ||
                                                    #ponoviti 3 puta taj niz
print(matrix_full)

#isti primer sa Numpy bibliotekom za pravljenje jednog random niza 3x3:
matrix_numpy=np.random.randint(1,100, size=(3,3))
#jedna matrica               ||                      ||
         #random niz sa brojevima od 1 do 100        ||
                             #napraviti 3 reda sa 3 kolone tih random brojeva
print(matrix_numpy)