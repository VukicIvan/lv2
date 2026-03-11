# zadatak3.py
import numpy as np
import matplotlib.pyplot as plt

img = plt.imread('road.jpg')[:,:,0].copy()  # Grayscale[file:1]

fig, axs = plt.subplots(2, 3, figsize=(15,10))

# a) Posvijetli (pomnoži s faktorom)
posvijetljeno = np.clip(img * 1.5, 0, 1)
axs[0,0].imshow(posvijetljeno, cmap='gray')
axs[0,0].set_title('Posvijetljeno')

# b) Druga četvrtina po širini
h, w = img.shape
axs[0,1].imshow(img[:, w//4:2*w//4], cmap='gray')
axs[0,1].set_title('Druga četvrtina')

# c) Rotacija 90° clockwise
rotirano = np.rot90(img, k=1)
axs[0,2].imshow(rotirano, cmap='gray')
axs[0,2].set_title('Rotirano 90° CW')

# d) Zrcali (horizontalno)
zrcaljeno = np.fliplr(img)
axs[1,0].imshow(zrcaljeno, cmap='gray')
axs[1,0].set_title('Zrcaljeno horizontalno')

axs[1,1].imshow(img, cmap='gray')
axs[1,1].set_title('Original')
plt.tight_layout()
plt.show()
