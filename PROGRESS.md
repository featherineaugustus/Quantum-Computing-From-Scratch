# Development and validation

| Notebook | Content | Python compile | End-to-end execution |
| --- | --- | --- | --- |
| 01 · Qubits | Written | Passed | Passed |
| 02 · Gates | Written | Passed | Passed |
| 03 · Multiple qubits | Written | Passed | Passed |
| 04 · Circuits | Written | Passed | Passed |
| 05 · Protocols | Written | Passed | Passed |
| 06 · Search | Written | Passed | Passed |
| 07 · QFT and Shor | Written | Passed | Passed |
| 08 · Noise and limits | Written | Passed | Passed |
| 09 · Optional ML | Written | Passed | Passed |

The development machine's available CPython 3.12.4 parsed every notebook JSON file and compiled every code cell. Independent standard-library calculations passed for interference, Bell parity, teleportation recovery, Grover amplification, the toy factors of 15, single-bit repetition correction, symmetric readout and the classifier feature identity.

All nine notebooks passed `python scripts/validate_notebooks.py` on Windows with CPython 3.12.13 and the pins in `requirements.txt`. The validator passes the isolated kernel manager directly to nbclient. Windows emitted warnings about the ZeroMQ event loop and a read-only IPython history database during the run.

A `uv.lock` was generated from the existing dependency pins. `uv sync --locked` created the standard `.venv` with CPython 3.12.10, and `uv run python scripts/validate_notebooks.py` passed all nine notebooks. Windows emitted a ZeroMQ event-loop warning during validation.

A readability pass added a beginner-friendly opening to every lesson and a first-pass study route in the README. All notebook files parsed and all code cells compiled again after these edits.
