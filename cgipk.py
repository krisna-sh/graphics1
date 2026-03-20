import matplotlib.pyplot as plt

def dda_line(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))

    x_inc = dx / steps
    y_inc = dy / steps

    x = x1
    y = y1

    x_points = []
    y_points = []

    for i in range(steps + 1):
        x_points.append(round(x))
        y_points.append(round(y))
        x += x_inc
        y += y_inc

    return x_points, y_points


def bresenham_circle(xc, yc, r):
    x = 0
    y = r
    p = 3 - 2 * r

    x_points = []
    y_points = []

    while x <= y:
        points = [
            (xc + x, yc + y), (xc - x, yc + y),
            (xc + x, yc - y), (xc - x, yc - y),
            (xc + y, yc + x), (xc - y, yc + x),
            (xc + y, yc - x), (xc - y, yc - x)
        ]

        for point in points:
            x_points.append(point[0])
            y_points.append(point[1])

        if p < 0:
            p = p + 4 * x + 6
        else:
            p = p + 4 * (x - y) + 10
            y -= 1

        x += 1

    return x_points, y_points


plt.figure()

body = [
    (25, 25, 110, 25),
    (110, 25, 110, 70),
    (110, 70, 25, 70),
    (25, 70, 25, 25)
]

for line in body:
    x, y = dda_line(*line)
    plt.plot(x, y, 'k.')

roof = [
    (40, 70, 60, 95),
    (60, 95, 85, 95),
    (85, 95, 100, 70)
]

for line in roof:
    x, y = dda_line(*line)
    plt.plot(x, y, 'k.')

left_wheel_x, left_wheel_y = bresenham_circle(50, 12, 11)
plt.plot(left_wheel_x, left_wheel_y, 'k.')

right_wheel_x, right_wheel_y = bresenham_circle(90, 12, 11)
plt.plot(right_wheel_x, right_wheel_y, 'k.')

plt.gca().set_aspect('equal', adjustable='box')
plt.title("Car Structure using DDA & Bresenham")
plt.grid(True)
plt.xlim(0, 140)
plt.ylim(0, 120)

plt.show()