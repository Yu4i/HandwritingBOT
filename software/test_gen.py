import numpy as np
import matplotlib.pyplot as plt

def generate_fake_handwriting():
    """Generates a list of (x, y) coordinates forming a spiral."""
    points = []
    # Create a spiral pattern (Simulating complex movement)
    for t in np.linspace(0, 10 * np.pi, 500):
        x = t * np.cos(t)
        y = t * np.sin(t)
        points.append((x, y))
    return points

# --- Main Execution ---
path = generate_fake_handwriting()

# Visualize what the robot WOULDA drawn
x_vals, y_vals = zip(*path)

plt.figure(figsize=(6, 6))
plt.plot(x_vals, y_vals, label="Pen Path")
plt.scatter(x_vals[0], y_vals[0], color='green', label="Start")
plt.scatter(x_vals[-1], y_vals[-1], color='red', label="End")
plt.title("Robot Path Simulation")
plt.legend()
plt.grid(True)
plt.show()