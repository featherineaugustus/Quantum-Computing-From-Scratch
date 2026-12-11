# Topic notes

The notebook openings introduce each idea with an example. Use these notes after that first pass to connect the example to the technical terms and revisit the main result.

## 1 · Qubits
A pure qubit is a unit vector modulo global phase. A measurement projects onto a chosen orthonormal basis and samples squared overlaps. The Bloch sphere quotients out global phase and shows relative phase as azimuth. For an equal-amplitude state, changing azimuth preserves the Z distribution while rotating the X and Y expectations. [Notebook 01](../notebooks/01_qubits.ipynb)

## 2 · Gates
Unitary maps preserve inner products, so they represent reversible closed-system evolution. Pauli matrices and their exponentials form a convenient vocabulary for flips, phases and continuous axis rotations. H translates between Z and X bases. In the H–phase–H experiment, two paths contribute to each outcome, with cancellation at phase zero for outcome 1. [Notebook 02](../notebooks/02_quantum_gates.ipynb)

## 3 · Multiple qubits
Represent the amplitudes of a bipartite pure state as a matrix with one subsystem index per axis. Rank one means the amplitudes factor. For Bell states, each subsystem alone is maximally mixed, yet matched-basis measurements have structured joint outcomes. A classical mixture of two computational-basis strings can reproduce a single histogram while missing the coherences that a second measurement basis probes. [Notebook 03](../notebooks/03_multiple_qubits.ipynb)

## 4 · Circuits
Read gates in temporal order and multiply their matrices in reverse written order. For Qiskit, wire 0 contributes the least significant bit of the basis index. Classical bit assignments determine count keys. Use statevectors to inspect complex amplitudes and samplers to estimate measurement probabilities, with uncertainty set by the number of shots. [Notebook 04](../notebooks/04_quantum_circuits.ipynb)

## 5 · Protocols
Preservation of overlaps rules out a universal cloner for unknown nonorthogonal pure states. Teleportation transfers a state using an entangled pair and two classical bits that identify a Pauli correction. Dense coding transfers two classical bits by encoding one of four orthogonal Bell states, given a shared Bell pair and one transmitted qubit. In both cases account for the shared entanglement and communication. [Notebook 05](../notebooks/05_quantum_protocols.ipynb)

## 6 · Search
Search addresses are coherently queried. A phase oracle marks a subspace and the diffusion reflection amplifies its weight. The rotation step depends on the marked fraction, so overshooting lowers success. The quadratic query advantage compares coherent predicate calls against classical predicate calls and makes separate assumptions about building and running the oracle. [Notebook 06](../notebooks/06_quantum_search.ipynb)

## 7 · Fourier transform and Shor
The positive-sign QFT turns periodic amplitude structure into frequency structure. Phase estimation uses controlled powers to write an eigenphase into a phase ramp. Modular multiplication provides a family of eigenphases whose denominators divide the order. Continued fractions and modular checks recover candidate orders. An even order with a nontrivial square root of unity yields factors via gcd. [Notebook 07](../notebooks/07_qft_and_shor.ipynb)

## 8 · Noise and limits
Density matrices describe mixtures and loss of coherence. Readout errors corrupt classical labels; quantum channels change the state itself. Error correction extracts parities shared by all components of an error branch and uses them to choose a recovery. A scalable advantage claim must include error-correction overhead, encoding, execution and readout alongside a classical baseline. [Notebook 08](../notebooks/08_noise_and_limits.ipynb)

## 9 · Quantum machine learning
A circuit can compute a feature by encoding input, evolving parametrically and estimating an observable. Classical optimization then fits trainable parameters. Compare against baselines with equivalent feature access. Consider data loading, shot variance, gradient quality and total training compute as system size grows. [Notebook 09](../notebooks/09_quantum_ml_optional.ipynb)
