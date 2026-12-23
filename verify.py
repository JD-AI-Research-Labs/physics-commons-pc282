"""Finite checks for the all-qubit construction in PC-282. Uses NumPy."""

from itertools import product
from math import pi, sin, sqrt

import numpy as np


X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1, -1])
PLUS_MINUS = np.array([[1, 1], [1, -1]], dtype=complex) / sqrt(2)
PAULI = np.array([X, Y, Z])


def rotations(rng, d):
    """Haar SU(2) via a uniform first column."""
    z = rng.normal(size=(d, 2)) + 1j*rng.normal(size=(d, 2))
    z /= np.linalg.norm(z, axis=1, keepdims=True)
    return np.stack((z, np.column_stack((-z[:, 1].conj(), z[:, 0].conj()))), axis=2)


def state(u):
    """Tensor axes in order I_1,...,I_m,R,C,B."""
    d = len(u)
    tensor = np.empty((d, 2, 2, 2), dtype=complex)
    for x, r in product(range(d), range(2)):
        parity = (bin(x).count("1") + r) % 2
        tensor[x, r] = np.outer(PLUS_MINUS[:, parity], u[x, :, r])
    return tensor.reshape((2,)*(d.bit_length() + 2)) / sqrt(2*d)


def unbiased_basis(v, w):
    """A spin basis perpendicular to both Bloch vectors, including parallel cases."""
    a, b = [np.array([np.vdot(z, p@z).real for p in PAULI]) for z in (v, w)]
    axis = np.cross(a, b)
    if np.linalg.norm(axis) < 1e-12:
        axis = np.cross(a, np.eye(3)[np.argmin(np.abs(a))])
    axis /= np.linalg.norm(axis)
    return np.linalg.eigh(np.einsum("i,ijk->jk", axis, PAULI))[1]


def branches(psi, u):
    """Contract the full state with all helper bras. Return two endpoint axes."""
    m = psi.ndim - 3
    for bits in product(range(2), repeat=m):
        idx = int("".join(map(str, bits)), 2)
        for c in range(2):
            yield "RB", psi[bits + (slice(None), c)]
        for bra in (u[idx] @ PLUS_MINUS).conj().T:
            yield "CR", (psi[bits] @ bra).T
    for j in range(m):
        for other in product(range(2), repeat=m-1):
            left, right = other[:j], other[j:]
            indices = [int("".join(map(str, left + (t,) + right)), 2) for t in (0, 1)]
            for r in range(2):
                block = psi[left + (slice(None),) + right + (r,)]
                v, w = u[indices, :, r]
                for bra in unbiased_basis(v, w).conj().T:
                    yield f"CI{j+1}", (block @ bra).T


def chain_loss(pair, size):
    """Sum actual loss probabilities in a chain for one normalized branch."""
    # The second endpoint Schmidt vectors are columns of this unitary.
    basis = sqrt(2)*pair.T
    results = []
    for j in range(2*size):
        angle = j*pi/(2*size)
        op = np.cos(angle)*Z + np.sin(angle)*X
        results.append(op if j % 2 == 0 else basis @ op @ basis.conj().T)
    total = 0.0
    for j in range(2*size):
        k = (j+1) % (2*size)
        a, b = (j, k) if j % 2 == 0 else (k, j)
        corr = np.vdot(pair, results[a] @ pair @ results[b].T).real
        total += (1 + corr)/2 if k == 0 else (1 - corr)/2
    return total


def main():
    m, size = 3, 8
    n, d = m + 3, 2**m
    rng = np.random.default_rng(282)
    u, other = rotations(rng, d), rotations(rng, d)
    psi = state(u)
    tol = 1e-11
    check_distance = np.linalg.norm(u[:, :, 0]-other[:, :, 0])/sqrt(d)
    assert abs(np.linalg.norm(psi-state(other))-check_distance) < tol
    for j in range(n):
        partial = np.moveaxis(psi, j, 0).reshape(2, -1)
        assert np.linalg.norm(partial @ partial.conj().T - np.eye(2)/2) < tol

    probabilities = {}
    bell_sum = 0
    count = 0
    for edge, raw in branches(psi, u):
        prob = np.vdot(raw, raw).real
        assert abs(prob - 1/(2*d)) < tol
        probabilities[edge] = probabilities.get(edge, 0) + prob
        pair = raw / sqrt(prob)
        assert np.linalg.norm(pair @ pair.conj().T - np.eye(2)/2) < tol
        bell_sum += prob*chain_loss(pair, size)
        count += 1
    assert len(probabilities) == n-1 and count == (n-1)*2*d
    assert all(abs(p-1) < tol for p in probabilities.values())
    theory = 2*size*(n-1)*sin(pi/(4*size))**2
    assert abs(bell_sum - theory) < tol

    def losses(bits):
        return sum(a != b for a, b in zip(bits, bits[1:])) + (bits[0] == bits[-1])

    minimum = min(map(losses, product(range(2), repeat=2*size)))
    assert minimum == 1
    print(f"n = {n}, M = {size}, seed = 282")
    print(f"State distance identity and {n} single-qubit marginals passed.")
    print(f"{len(probabilities)} edges, {count} histories, each of probability 1/{2*d}.")
    print(f"All conditional pairs maximally entangled within tolerance {tol:g}.")
    print(f"Local chain minimum = {minimum} over {2**(2*size)} deterministic assignments.")
    print(f"Sum of joint losses from the state = {bell_sum:.12f}")
    print(f"Equation (1) upper bound on NS2 weight = {theory:.12f}")
    print("Fixed-cut locality for all POVMs is an asymptotic proof, unchecked by this example.")


if __name__ == "__main__":
    main()
