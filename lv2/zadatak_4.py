# zadatak4.py
import numpy as np
import matplotlib.pyplot as plt

crn = np.zeros((50,50))
bijel = np.ones((50,50))
gore = np.hstack((crn, bijel))
dolje = np.hstack((bijel, crn))
slika = np.vstack((gore, dolje))

plt.imshow(slika, cmap='gray')
plt.axis('off')
plt.title('Šahovnica')
plt.show()
