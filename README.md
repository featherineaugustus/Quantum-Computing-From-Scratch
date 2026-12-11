# Quantum Computing From Scratch

A CPU-only course for a mathematically experienced computer scientist starting quantum computing. The eight core lessons take approximately 8–12 hours. Each lesson builds the mathematics and a NumPy implementation, checks the equivalent behavior in Qiskit, and ends with practice and solutions.

## Start here

Start with [Notebook 01](notebooks/01_qubits.ipynb) and read the **First pass** section before the equations. Each notebook opens with an everyday example and tells you what to look for in an experiment. The first-pass sections assume no quantum computing background. You can read them directly on GitHub or in JupyterLab.

1. Read the example and make a prediction in your own words.
2. Run the notebook from top to bottom and compare your prediction with the output.
3. Return to the math and the NumPy cells to see where the result came from. Use the Qiskit version to check how the same idea appears in a circuit.
4. Try the practice questions, then read the solutions.

A *qubit* gives a 0 or 1 when measured. A *gate* changes the qubit's state. A *circuit* is a series of gates and readouts. A *shot* is one run that produces a readout. The [glossary](docs/glossary.md) has more terms as you need them.

## Install and launch

Use 64-bit CPython 3.11 or 3.12 and run from the repository root. No IBM account or hardware is needed.

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab
```

**macOS or Linux**

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyterlab
```

Open a notebook, select the Python 3 kernel from the project environment, and use **Restart Kernel and Run All Cells**. Change one experiment parameter at a time, predict the effect first, and attempt the exercises before reading the solutions. Seeds fix the random streams within the installed environment. Numerical assertions use tolerances where appropriate. Top-level dependencies are pinned. Transitive packages and platform-specific libraries may differ.

## Learning sequence

| Lesson | Goal |
| --- | --- |
| [01 · Qubits](notebooks/01_qubits.ipynb) | Use amplitudes, the Born rule and the Bloch sphere. |
| [02 · Gates](notebooks/02_quantum_gates.ipynb) | Compose unitaries and use interference to observe phase. |
| [03 · Multiple qubits](notebooks/03_multiple_qubits.ipynb) | Use tensor products and distinguish entanglement from classical correlation. |
| [04 · Circuits](notebooks/04_quantum_circuits.ipynb) | Translate NumPy circuits to Qiskit and compare exact and sampled results. |
| [05 · Protocols](notebooks/05_quantum_protocols.ipynb) | Explain no-cloning, teleportation and dense coding. |
| [06 · Search](notebooks/06_quantum_search.ipynb) | Derive Grover's rotation and interpret oracle query complexity. |
| [07 · QFT and Shor](notebooks/07_qft_and_shor.ipynb) | Use phase estimation and factor 15 with toy period finding. |
| [08 · Noise and limits](notebooks/08_noise_and_limits.ipynb) | Model noisy measurements and correct single bit flips. |
| [09 · Optional ML](notebooks/09_quantum_ml_optional.ipynb) | Train a variational classifier and evaluate classical baselines. |

## Repository guide

- [Topic notes](docs/topics.md), [glossary](docs/glossary.md) and [mathematical cheat sheet](docs/math-cheat-sheet.md) are companion references.
- [PLAN.md](PLAN.md) records the original curriculum. [PROGRESS.md](PROGRESS.md) records development and validation status.
- [AGENTS.md](AGENTS.md) gives maintenance guidance. [requirements.txt](requirements.txt) defines the environment.

## Validate all notebooks

From the repository root, run `python scripts/validate_notebooks.py` using the project environment's interpreter. The runner validates the notebook schema and executes each lesson in a fresh kernel using that same interpreter. It reports individual outcomes and exits unsuccessfully if any lesson fails. The checked-in notebooks are kept free of generated outputs.

## Further reading

- [IBM Quantum Learning · Basics of Quantum Information](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information)
- [IBM Quantum · Exact simulation with Qiskit SDK primitives](https://quantum.cloud.ibm.com/docs/en/qiskit/simulate-with-qiskit-sdk-primitives)
- [Qiskit Aer · AerSimulator](https://qiskit.github.io/qiskit-aer/stubs/qiskit_aer.AerSimulator.html)
