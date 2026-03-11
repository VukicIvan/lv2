import numpy as np
import matplotlib.pyplot as plt

data = np.genfromtxt('data.csv', delimiter=',', skip_header=1)
spol = data[:, 0]  # 1 muk, 0 žen
visina = data[:, 1]
masa = data[:, 2]

print(f"Broj osoba: {len(data)}")  # a[file:1]

plt.scatter(visina, masa)  # b[file:1]
plt.xlabel('Visina (cm)')
plt.ylabel('Masa (kg)')
plt.show()

plt.scatter(visina[::50], masa[::50])  # c[file:1]
plt.show()

print(f"Min vis: {np.min(visina):.1f}, Max: {np.max(visina):.1f}, Prosjek: {np.mean(visina):.1f}")  # d[file:1]

mukaci = data[spol == 1]
zena = data[spol == 0]
print(f"Muk: min {np.min(mukaci[:,1]):.1f}, max {np.max(mukaci[:,1]):.1f}, prosjek {np.mean(mukaci[:,1]):.1f}")  # e[file:1]
print(f"Žen: min {np.min(zena[:,1]):.1f}, max {np.max(zena[:,1]):.1f}, prosjek {np.mean(zena[:,1]):.1f}")