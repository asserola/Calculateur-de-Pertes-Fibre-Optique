from perte import FibrePerte
from plotter import plot_fiber_losses

# Initialisation interactive
print("=== Configuration de la Fibre Optique ===")
fiber = FibrePerte()

# Résumé des pertes
fiber.summary()

# Visualisation
plot_fiber_losses(fiber)