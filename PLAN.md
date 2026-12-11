# Quantum Computing — Hands-on Learning Plan

## 1. Goal and scope

Learn quantum computing from a computer scientist's perspective: understand the mathematics, implement the fundamentals from scratch in NumPy, and reproduce them with Qiskit. Assume familiarity with Python, linear algebra, probability and machine learning, but no quantum physics background.

**Target:** 8 core notebooks + 1 optional ML notebook; approximately 8–12 hours for the core. Work locally on a CPU; no paid services, GPU or quantum hardware required.

By the end, I should be able to explain qubits, measurement, interference, entanglement, quantum circuits, basic algorithms, their advantages and their limitations.

## 2. Notebook roadmap

| Notebook | Learn | Hands-on experiments |
|---|---|---|
| `01_qubits.ipynb` | Classical bits vs. qubits; complex amplitudes; normalization; Born rule; global vs. relative phase | Represent states as NumPy vectors; simulate measurement; plot outcome frequencies; visualize a qubit on the Bloch sphere. |
| `02_quantum_gates.ipynb` | X, Y, Z, H, phase and rotation gates; unitary matrices; interference | Implement gates using matrix multiplication; verify H² = I; show how H–Z–H changes measurement outcomes compared with H–H. |
| `03_multiple_qubits.ipynb` | Tensor products; CNOT; entanglement; product vs. Bell states | Construct two-qubit states using `np.kron`; create a Bell pair; compare it with independent random bits using measurements in Z and X bases. |
| `04_quantum_circuits.ipynb` | Circuit diagrams; registers; gate composition; statevector vs. shot-based simulation | Reproduce notebooks 1–3 in Qiskit; draw circuits; compare exact probabilities against sampled histograms; explain qubit ordering. |
| `05_quantum_protocols.ipynb` | No-cloning; quantum teleportation; superdense coding | Teleport an arbitrary qubit with measurement, two classical bits and conditional corrections; verify fidelity; decode two classical bits using an entangled pair and one transmitted qubit. |
| `06_quantum_search.ipynb` | Oracles; phase kickback; Grover's algorithm; query complexity | Search 4 or 8 candidates; implement the oracle and diffusion operator; plot success probability by iteration; compare classical and quantum oracle queries, including assumptions. |
| `07_qft_and_shor.ipynb` | Quantum Fourier transform (QFT); phase estimation; period finding; why Shor's algorithm matters | Compare QFT with a normalized inverse DFT (explain sign conventions); demonstrate phase estimation; factor 15 using a transparent toy period-finding example, clearly identifying any simplifications. |
| `08_noise_and_limits.ipynb` | Decoherence; gate/readout noise; error correction; hardware constraints; quantum advantage | Add noise to Bell circuits with Qiskit Aer; compare ideal and noisy results; demonstrate a three-qubit bit-flip code; calculate statevector memory growth as qubit count increases. |
| `09_quantum_ml_optional.ipynb` | Data encoding; parameterized circuits; hybrid quantum-classical optimization | Train a tiny variational quantum classifier on a toy binary dataset; compare against logistic regression; discuss encoding costs, trainability and why this does not prove quantum advantage. |

## 3. Setup

Use a compatible Python 3.11+ environment and the following dependencies:

- NumPy, SciPy, Matplotlib, JupyterLab, ipykernel
- Qiskit (including visualization dependencies), Qiskit Aer
- scikit-learn (optional ML lesson), nbclient (notebook validation)

Codex should verify compatible package versions, pin tested dependencies in `requirements.txt`, and use current documented APIs (e.g. `QuantumCircuit`, `Statevector`, `StatevectorSampler`, `AerSimulator`). Avoid deprecated Qiskit APIs.

```text
quantum-computing/
├── PLAN.md
├── README.md
├── requirements.txt
├── PROGRESS.md
└── notebooks/
    └── 01_qubits.ipynb ... 09_quantum_ml_optional.ipynb
```

## 4. Teaching format for every notebook

1. **Intuition:** What problem are we solving, and why does it matter?
2. **Theory:** Explain each new symbol and equation, with a small numerical example. Introduce physics only as needed.
3. **From scratch:** Use NumPy to expose the underlying computation whenever practical.
4. **Framework:** Show the equivalent Qiskit implementation where relevant.
5. **Experiment:** Include editable parameters, circuit diagrams and plots; explain expected and observed results.
6. **Practice:** Add 2–3 short exercises, with solutions at the end under a separate heading.
7. **Recap:** Summarize key takeaways, common misconceptions and 3 self-check questions.

Keep notebooks self-contained, concise, reproducible (fixed random seeds where applicable), and runnable top-to-bottom. Use assertions for important results. Keep simulation sizes small, and distinguish exact mathematical results, finite-shot estimates and real hardware performance.

## 5. Instructions for Codex

Read this plan and create the repository structure, setup instructions and **Notebook 01 only** first. Explain how I can run it locally. Execute the notebook to validate its outputs, and report any failures honestly. Do not generate the remaining notebooks until I approve the first one's teaching style.

When I say `next lesson`, review my progress, briefly recap the prerequisite concepts, build and validate the next notebook, and walk me through it as a tutor. Do not assume I understand a concept simply because I can run the code. Update `PROGRESS.md` after each lesson.

Prioritize understanding over coverage. Correct misconceptions explicitly: superposition is not direct access to every answer, entanglement cannot transmit information faster than light, and quantum computers are not faster for every problem. Avoid claiming hardware speedups from classical simulations.

## 6. References

- [IBM Quantum Learning — Basics of Quantum Information](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information)
- [IBM Quantum Learning — course catalog](https://quantum.cloud.ibm.com/learning/en/courses)
- [IBM — Build and run your first quantum program](https://quantum.cloud.ibm.com/learning/en/courses/use-a-qc-today/build-and-run-your-first-quantum-program)
- [Qiskit documentation](https://quantum.cloud.ibm.com/docs/en/)
