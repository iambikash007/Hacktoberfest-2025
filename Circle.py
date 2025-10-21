import matplotlib.pyplot as plt
import numpy as np
import time

# Circle parameters
r = 2                     # radius
theta = np.linspace(0, 2 * np.pi, 100)

# Base circle coordinates
x = r * np.cos(theta)
y = r * np.sin(theta)

plt.ion()  # Turn on interactive mode
fig, ax = plt.subplots()

# Set equal aspect ratio
ax.set_aspect('equal')
ax.set_xlim(-3, 3)
ax.set_ylim(-3, 3)

# Create the circle
circle_line, = ax.plot(x, y, 'b', linewidth=2)
dot, = ax.plot([r], [0], 'ro')  # a red point on the circle edge

# Rotate continuously
angle = 0
while True:
    # Apply rotation matrix
    rot_x = np.cos(angle) * x - np.sin(angle) * y
    rot_y = np.sin(angle) * x + np.cos(angle) * y
    
    circle_line.set_data(rot_x, rot_y)
    dot.set_data([r * np.cos(angle)], [r * np.sin(angle)])  # rotate the dot
    
    plt.draw()
    plt.pause(0.05)
    
    angle += 0.1
