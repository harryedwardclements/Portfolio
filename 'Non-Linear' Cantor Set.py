import matplotlib.pyplot as plt

line = [1,3]
depth = 4

def divide(line, level=0):
    plt.plot(line, [level, level], color='k', lw=3, solid_capstyle="butt")
    if level < depth:
        divide(line[:2], level+1)
        divide(line[2:], level+1)

divide(line)
plt.gca().invert_yaxis()
plt.show()