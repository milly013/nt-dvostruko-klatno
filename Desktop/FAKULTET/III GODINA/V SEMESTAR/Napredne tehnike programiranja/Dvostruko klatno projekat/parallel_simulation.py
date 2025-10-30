import csv
import time
from multiprocessing import Pool
from utils import simulate

def run_simulation(params):
    """
    Pomoćna funkcija koju poziva svaki proces.
    params = (id_simulacije, theta1_0, theta2_0)
    """
    sim_id, theta1_0, theta2_0 = params
    omega1_0 = 0.0
    omega2_0 = 0.0
    dt = 0.01
    steps = 10

    results = simulate(theta1_0, theta2_0, omega1_0, omega2_0, dt, steps)

    output_path = f"output/output_parallel_{sim_id}.csv"
    with open(output_path, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["time", "theta1", "theta2", "x1", "y1", "x2", "y2"])
        writer.writerows(results)

    print(f"[Proces {sim_id}] Rezultati sačuvani u: {output_path}")
    return output_path


if __name__ == "__main__":
    # Definiši različite početne uslove za više paralelnih simulacija
    simulations = [
        (1, 1.0, 1.2),
        (2, 1.1, 1.3),
        (3, 0.9, 1.1),
        (4, 1.2, 1.4),
    ]

    start_time = time.time()

    # Pokreni paralelno izvođenje simulacija
    with Pool(processes=4) as pool:
        pool.map(run_simulation, simulations)

    end_time = time.time()
    print(f"\nSve simulacije završene za {end_time - start_time:.2f} sekundi.")
