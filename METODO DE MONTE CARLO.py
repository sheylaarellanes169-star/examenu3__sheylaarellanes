import random
import math
def monte_carlo_pi(n):
    puntos_dentro = 0

    for _ in range(n):
        x = random.random()
        y = random.random()
        if x*x + y*y <= 1:
            puntos_dentro += 1

    return 4* puntos_dentro / n

# Ejemplo
print("Aproximación de π:", monte_carlo_pi(10000000), math.pi)
