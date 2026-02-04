import turtle
import time
import numpy as np

def normal(mu, var):
    x = np.random.normal(mu, var)
    return(x)

def rec_draw(l, r, x, xd, t, pen):
    """Recursively draw each section of the Cantor set, until the set
    number of rows has been met."""
    if x < t:
        # Draw the first full line, is redundant after first recursion
        pen.up()
        pen.goto(l, (-(x - 1) * xd))
        pen.down()
        pen.goto(r, (-(x - 1) * xd))

        # Find the length of each of the Lesser lines
        Lmu = 0.5*(r - l)
        Rmu = 0.3*(r - l)
        diffl = normal(Lmu, 0.05*(r - l))
        diffr = normal(Rmu, 0.03*(r - l))

        # Draw the first Lesser line (1/3)
        pen.up()
        pen.goto(l, -x * xd)
        pen.down()
        pen.goto(l + diffl, -x * xd)
        rec_draw(l, l + diffl, x + 1, xd, t, pen)

        # Draw the second Lesser line (3/3)
        pen.up()
        pen.goto(r - diffr, -x * xd)
        pen.down()
        pen.goto(r, -x * xd)
        rec_draw(r - diffr, r, x + 1, xd, t, pen)

    else:
        # End once the given number of lines has been met
        return

def main():
    # Create the pen and set its initial values
    pen = turtle.Turtle()
    pen.ht()
    pen.speed(0)

    # Set the values of the Cantor set
    left = -200   # The right boundary
    right = 200   # The left boundary
    starting_row = 0   # The location of the first row
    row_distance = 50  # The distance between rows
    rows = 4           # The number of rows

    # Draw the Cantor set
    rec_draw(left, right, starting_row, row_distance, rows, pen)
    time.sleep(500)

# Run the main method of the script
if __name__ == '__main__':
    main()