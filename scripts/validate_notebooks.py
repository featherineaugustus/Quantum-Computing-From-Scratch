"""Validate and execute each course notebook in an isolated kernel."""
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import nbformat
from jupyter_client import AsyncKernelManager
from jupyter_client.kernelspec import KernelSpecManager
from nbclient import NotebookClient


ROOT = Path(__file__).resolve().parents[1]
KERNEL = "quantum-course-validation"


def main():
    notebooks = sorted((ROOT / "notebooks").glob("*.ipynb"))
    if len(notebooks) != 9:
        print(f"Expected 9 notebooks, found {len(notebooks)}", file=sys.stderr)
        return 1

    failures = []
    with TemporaryDirectory() as directory:
        kernel_dir = Path(directory) / KERNEL
        kernel_dir.mkdir()
        (kernel_dir / "kernel.json").write_text(
            json.dumps({
                "argv": [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"],
                "display_name": "Quantum course validation",
                "language": "python",
            }),
            encoding="utf-8",
        )
        manager = KernelSpecManager(kernel_dirs=[directory], ensure_native_kernel=False)
        for path in notebooks:
            try:
                notebook = nbformat.read(path, as_version=4)
                nbformat.validate(notebook)
                NotebookClient(
                    notebook,
                    km=AsyncKernelManager(kernel_name=KERNEL, kernel_spec_manager=manager),
                    timeout=180,
                    resources={"metadata": {"path": str(path.parent)}},
                ).execute(cleanup_kc=True)
            except Exception as error:
                failures.append(path.name)
                print(f"FAIL {path.name}\n{error}", file=sys.stderr, flush=True)
            else:
                print(f"PASS {path.name}", flush=True)

    print(f"{len(notebooks) - len(failures)}/{len(notebooks)} notebooks passed.")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
