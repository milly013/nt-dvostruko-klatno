import math
import numpy as np

# Gravitaciona konstanta
g = 9.81

# Parametri sistema (možeš menjati kasnije)
L1 = 1.0  # dužina prvog klatna (m)
L2 = 1.0  # dužina drugog klatna (m)
m1 = 1.0  # masa prvog klatna (kg)
m2 = 1.0  # masa drugog klatna (kg)


def derivatives(state):
    """
    Izračunava izvode stanja za dvostruko klatno.
    state = [theta1, omega1, theta2, omega2]
    """
    theta1, omega1, theta2, omega2 = state

    delta = theta2 - theta1

    denom1 = (m1 + m2) * L1 - m2 * L1 * math.cos(delta) * math.cos(delta)
    denom2 = (L2 / L1) * denom1

    dtheta1_dt = omega1
    dtheta2_dt = omega2

    domega1_dt = (
        m2 * L1 * omega1 * omega1 * math.sin(delta) * math.cos(delta)
        + m2 * g * math.sin(theta2) * math.cos(delta)
        + m2 * L2 * omega2 * omega2 * math.sin(delta)
        - (m1 + m2) * g * math.sin(theta1)
    ) / denom1

    domega2_dt = (
        -m2 * L2 * omega2 * omega2 * math.sin(delta) * math.cos(delta)
        + (m1 + m2)
        * (
            g * math.sin(theta1) * math.cos(delta)
            - L1 * omega1 * omega1 * math.sin(delta)
            - g * math.sin(theta2)
        )
    ) / denom2

    return np.array([dtheta1_dt, domega1_dt, dtheta2_dt, domega2_dt])


def rk4_step(state, dt):
    """
    Jedan korak Runge-Kutta 4. reda (RK4)
    """
    k1 = derivatives(state)
    k2 = derivatives(state + 0.5 * dt * k1)
    k3 = derivatives(state + 0.5 * dt * k2)
    k4 = derivatives(state + dt * k3)

    new_state = state + (dt / 6.0) * (k1 + 2*k2 + 2*k3 + k4)
    return new_state


def simulate(theta1_0, theta2_0, omega1_0, omega2_0, dt, steps):
    """
    Glavna funkcija simulacije dvostrukog klatna.
    Vraća listu stanja (po iteracijama).
    """
    state = np.array([theta1_0, omega1_0, theta2_0, omega2_0])
    results = []

    for i in range(steps):
        # Izračunavanje koordinata za crtanje
        theta1, omega1, theta2, omega2 = state
        x1 = L1 * math.sin(theta1)
        y1 = -L1 * math.cos(theta1)
        x2 = x1 + L2 * math.sin(theta2)
        y2 = y1 - L2 * math.cos(theta2)

        results.append([i * dt, theta1, theta2, x1, y1, x2, y2])

        state = rk4_step(state, dt)

    return results
