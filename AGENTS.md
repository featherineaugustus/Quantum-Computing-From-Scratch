# Repository maintenance

- Preserve the nine lesson paths and the progression in PLAN.md. The learner knows mathematics, Python and machine learning and is new to quantum computing.
- Open each notebook with a first-pass explanation for a general reader, an everyday example, and a concrete observation to make in the experiment.
- Make each notebook self-contained. Introduce intuition, symbols and a numerical example before code. Build the small NumPy model before showing Qiskit.
- Include editable experiments, fixed random seeds where relevant, assertions, short exercises, solutions, and three self-check questions.
- State conventions explicitly, especially tensor indexing, Qiskit bit order, Fourier signs and classical measurement registers.
- Distinguish exact simulation, sampling, noisy models and device performance. Explain query-model assumptions and classical baselines.
- Keep outputs cleared when editing notebooks. Run `python scripts/validate_notebooks.py` after changes, using the pinned environment. Record the observed result and any blockers in PROGRESS.md.
- Update companion notes and requirements when changing the curriculum or dependencies.
