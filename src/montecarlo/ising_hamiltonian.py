import numpy as np
import networkx as nx
from .bitstring import BitString


class IsingHamiltonian:
    """
    Ising Hamiltonian on a graph G.

    E(s) = sum_{(i,j) in edges} J_ij * s_i * s_j  +  sum_i mu_i * s_i

    where s_i = +/-1 spins.
    """

    def __init__(self, G: nx.Graph):
        self.G = G
        self.N = G.number_of_nodes()
        self.mu = np.zeros(self.N)

    def set_mu(self, mu: np.ndarray):
        """Set the on-site magnetic field vector."""
        self.mu = np.array(mu, dtype=float)

    def energy(self, config: BitString) -> float:
        """Compute the energy of a given BitString configuration."""
        spins = config.as_spin().astype(float)  # 0 -> -1, 1 -> +1

        # Interaction term
        E = 0.0
        for i, j, data in self.G.edges(data=True):
            J = data.get("weight", 1.0)
            E += J * spins[i] * spins[j]

        # Field term
        E -= np.dot(self.mu, spins)
        return float(E)

    def compute_average_values(self, T: int):
        """
        Compute exact thermal averages over all 2^N configurations.
        """
        beta = 1.0 / float(T)

        Z = 0.0
        avg_E  = 0.0
        avg_E2 = 0.0
        avg_M  = 0.0
        avg_M2 = 0.0

        conf = BitString(self.N)

        for idx in range(2 ** self.N):
            conf.set_integer_config(idx)
            E = self.energy(conf)
            M = float(np.sum(conf.as_spin()))
            w = np.exp(-beta * E)

            Z     += w
            avg_E  += w * E
            avg_E2 += w * E ** 2
            avg_M  += w * M
            avg_M2 += w * M ** 2

        avg_E  /= Z
        avg_E2 /= Z
        avg_M  /= Z
        avg_M2 /= Z

        Cv  = (avg_E2 - avg_E ** 2) / float(T) ** 2
        chi = (avg_M2 - avg_M ** 2) / float(T)

        return avg_E, avg_M, Cv, avg_M2
