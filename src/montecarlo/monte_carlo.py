import numpy as np
from .bitstring import BitString

class MonteCarlo:
    def __init__(self, ham):
        self.ham = ham
        self.N = ham.G.number_of_nodes()

    def run(self, T=1.0, n_samples=1000, n_burn=100):
        conf = BitString(self.N)
        E = []
        M = []

        for step in range(n_samples + n_burn):
            for i in range(self.N):
                E_old = self.ham.energy(conf)

                conf.flip_site(i)
                E_new = self.ham.energy(conf)

                dE = E_new - E_old

                if dE > 0:
                    if np.random.random() > np.exp(-dE / T):
                        conf.flip_site(i)

            if step >= n_burn:
                E.append(self.ham.energy(conf))
                M.append(np.sum(2 * conf.config - 1))

        return np.array(E), np.array(M)