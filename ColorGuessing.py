import numpy as np


def guess_color(colors, target):
    d = get_distances(colors, target)
    guess_index = get_nearest(d)
    color_names =  list(colors.keys())
    return color_names[guess_index]


def distance(x1,x2):
    return np.sqrt((np.sum((x1-x2)**2)))

def get_distances(colors, target):
    d = np.array([distance(i,target) for i in colors.values()])
    return d

def get_nearest(d):
    temp = np.argsort(d)
    return temp[0]