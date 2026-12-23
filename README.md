# A pure qubit state with two different Bell local weights

A written contribution to [Physics Commons PC-282](https://openrsi.foundation/openrsi-physics/#commons/p/PC-282).

Can a single copy of every genuinely multipartite entangled pure state reveal nonlocality against two groups whose members may coordinate their answers arbitrarily? [Li, Scholin and Zhang](https://arxiv.org/abs/2612.27125) already answer that question negatively. The distinction between arbitrary and internally nonsignaling group responses was also raised in [Challenge #1296](https://github.com/OpenRSI-Foundation/physics-commons/issues/1296).

## What this contribution adds

We obtain both of the following properties on **the same pure state with one qubit per party**, for every sufficiently large number of parties.

- Every local measurement experiment with finitely many settings and outcomes admits a two-group model across one fixed cut if each group can respond jointly to all its inputs. This is the Svetlichny model in PC-282.
- If each group must be nonsignaling internally in every hidden component, its possible share of the observed table can be made arbitrarily small. For a finite choice of settings indexed by $M$, this share is at most $\pi^2(n-1)/(8M)$ for $n$ parties.

The earlier preprint's Theorem 2 gives the joint separation with large local dimensions. Its Corollary 11 gives locality across every single-qubit cut of typical large qubit states. Our theorem keeps a fixed cut and establishes the additional weight conclusion on qubits. Every one-qubit marginal in the construction is maximally mixed.

## How it works

The index bits choose a rotation of one member of a Bell pair. Another qubit records the parity of the index and the other member of the pair in its phase. For any edge of a spanning tree the other parties can supply labels for a conditional Bell pair at the endpoints. All the corresponding settings enter one ordinary Bell table. There is no communication or removal of unsuccessful trials.

For the other direction, the controlled rotations are independent and random. A concentration argument controls all products of local measurements simultaneously, allowing application of the earlier preprint's Lemma 8. The [proof](paper.md) gives the construction, chained tests and uniformity argument. Existence is asymptotic. The tripartite question remains outside this result.

## Verification

Run `python3 verify.py` with NumPy installed. The [recorded output](check_output.txt) used Python 3.12.14 and NumPy 2.3.5. For a six-qubit example it checks all 80 helper histories, the conditional Bell pairs, the single-qubit marginals, and the loss probabilities of the chained tests. The example makes no claim of Svetlichny locality at six qubits.

The catalogue lists a Lean statement. Direct requests for the [official task package](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks/tree/main/tasks/PC-000282) returned HTTP 401 for the task sheet, Lean challenge and checker. The formal target and additional package rules have not been verified. This is a written proof using a result from a preprint, with local numerical checks and no official Lean verdict.

[Work log](log.md) · [Verification script](verify.py) · [Licenses](LICENSE.md)

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex with GPT-6 and delegated Codex agents searched the literature, developed and reviewed the argument, wrote the materials and ran the checks. No independent human verification is claimed.
