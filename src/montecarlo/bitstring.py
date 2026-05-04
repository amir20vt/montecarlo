import numpy as np


class BitString:
    """
    Simple class to implement a config of bits
    """

    def __init__(self, N):
        self.N = N
        self.config = np.zeros(N, dtype=int)

    def __repr__(self):
        out = ""
        for i in self.config:
            out += str(i)
        return out

    def __eq__(self, other):
        return all(self.config == other.config)

    def __len__(self):
        return len(self.config)

    def on(self):
        """Return number of bits that are on"""
        return np.sum(self.config == 1)

    def off(self):
        """Return number of bits that are off"""
        return np.sum(self.config == 0)

    def flip_site(self, i):
        """Flip the bit at site i"""
        self.config[i] = 1 - self.config[i]

    def integer(self):
        """Return the decimal integer corresponding to BitString"""
        return int(''.join(str(bit) for bit in self.config), 2)

    def set_config(self, s: list):
        """Set the config from a list of integers"""
        if len(s) != self.N:
            raise ValueError("Length must match N")
        self.config[:] = s

    def set_integer_config(self, dec: int):
        """
        Convert a decimal integer to binary

        Parameters
        ----------
        dec : int
            input integer
        """
        bin_str = format(dec, f'0{self.N}b')
        self.config = np.array([int(b) for b in bin_str], dtype=int)

    def as_spin(self):
        """Return config as +/-1 spins"""
        return 1 - 2 * self.config


