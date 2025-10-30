import csv
import time
from utils import simulate

# Parametri simulacije
theta1_0 = 1.0   # početni ugao prvog klatna (rad)
theta2_0 = 1.4   # početni ugao drugog klatna (rad)
omega1_0 = 0.0   # početna ugaona brzina 1
omega2_0 = 0.0   # početna ugaona brzina 2
dt = 0.01        # vremenski korak
steps = 1000    # broj iteracija

# Merenje vremena izvršavanja
start_time = time.time()

# Pokretanje simulacije
results = simulate(theta1_0, theta2_0, omega1_0, omega2_0, dt, steps)

# Kraj merenja vremena
end_time = time.time()
print(f"Simulacija završena u {end_time - start_time:.2f} sekundi.")

# Čuvanje rezultata u CSV fajl
output_path = "output/output_sequential.csv"
with open(output_path, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["time", "theta1", "theta2", "x1", "y1", "x2", "y2"])
    writer.writerows(results)

print(f"Rezultati sačuvani u fajl: {output_path}")
