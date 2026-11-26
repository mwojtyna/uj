import random


class IterA:
    def __init__(self):
        self.zero = True

    def __iter__(self):
        return self

    def __next__(self):
        out = 0 if self.zero else 1
        self.zero = not self.zero
        return out


class IterB:
    def __init__(self):
        self.dirs = ["N", "E", "S", "W"]

    def __iter__(self):
        return self

    def __next__(self):
        return random.choice(self.dirs)


class IterC:
    def __init__(self):
        self.cur = 0

    def __iter__(self):
        return self

    def __next__(self):
        out = (self.cur + 1) % 7
        self.cur += 1
        return out
