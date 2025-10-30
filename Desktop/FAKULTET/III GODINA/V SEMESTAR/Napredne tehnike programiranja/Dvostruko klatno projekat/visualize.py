import csv
import matplotlib.pyplot as plt

# Učitaj podatke iz CSV fajla (sekvencijalni rezultat)
times, x1, y1, x2, y2 = [], [], [], [], []
with open("output/output_sequential.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        times.append(float(row["time"]))
        x1.append(float(row["x1"]))
        y1.append(float(row["y1"]))
        x2.append(float(row["x2"]))
        y2.append(float(row["y2"]))

# Nacrtaj putanje klatna
plt.figure(figsize=(6, 6))
plt.plot(x1, y1, label="Prvo klatno (x1, y1)")
plt.plot(x2, y2, label="Drugo klatno (x2, y2)", color="red")
plt.xlabel("x koordinata")
plt.ylabel("y koordinata")
plt.title("Putanja dvostrukog klatna")
plt.legend()
plt.axis("equal")
plt.show()
