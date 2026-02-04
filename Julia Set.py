import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

x_res, y_res = 10000, 10000
xmin, xmax = -1.5, 1.5
width = xmax - xmin
ymin, ymax = -1.5, 1.5
height = ymax - ymin

z_abs_max = 10
max_iter = 1000

def julia_set(c):
    julia = np.zeros((x_res, y_res))
    for ix in range(x_res):
        for iy in range(y_res):
            z = complex(ix / x_res * width + xmin,
                        iy / y_res * height + ymin)
            iteration = 0
            while abs(z) <= z_abs_max and iteration < max_iter:
                z = z**2 + c
                iteration += 1
            iteration_ratio = iteration / max_iter
            julia[ix, iy] = iteration_ratio
    fig, ax = plt.subplots()
    ax.imshow(julia, interpolation='nearest', cmap=cm.gist_earth)
    plt.axis('off')
    plt.show()
    fig.savefig('julia_set.png', dpi=500)