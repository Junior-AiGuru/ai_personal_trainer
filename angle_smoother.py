import numpy as np
from collections import deque

class AngleSmoother:
    def __init__(self, window_size=7):
        self.window = deque(maxlen=window_size)

    def smooth(self, value):
        self.window.append(value)
        return np.mean(self.window)
