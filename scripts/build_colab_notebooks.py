"""Generate participant notebooks from the saved-output reference notebooks.

Run from any directory:
    python /path/to/PINN-PDE-Workshop/scripts/build_colab_notebooks.py

Only Python's standard library is required. Participants do not run this script.
"""
from pathlib import Path
import base64
import copy
import json

ROOT = Path(__file__).resolve().parents[1]
SOURCES = [
    "01_Introduction/01_PINN_Concepts.ipynb",
    "02_Forward_Problem/02_Heat_Equation_Forward_PINN.ipynb",
    "03_Inverse_Problem/03_Thermal_Diffusivity_Inverse_PINN.ipynb",
    "04_Sampling_and_Sensitivity/04_Collocation_and_Sensor_Placement.ipynb",
    "05_Validation_and_Limitations/05_PINN_Validation_and_Failure_Modes.ipynb",
]

def participant_copy(source_path):
    notebook = json.loads(source_path.read_text(encoding="utf-8"))
    cells = []
    for original in notebook["cells"]:
        cell = copy.deepcopy(original)
        metadata = cell.setdefault("metadata", {})
        tags = metadata.get("tags", [])
        if "github-only" in tags:
            continue
        if "reference-version-note" in tags:
            cell["source"] = [
                "**Participant version.** This notebook starts without saved computational "
                "outputs. Run the cells in order to generate your own plots and results. "
                "The concept diagrams in Module 01 are reading material and need no execution.\n"
            ]
            metadata["tags"] = ["participant-version-note"]
        if cell["cell_type"] == "code":
            cell["outputs"] = []
            cell["execution_count"] = None
            for key in ["execution", "ExecuteTime", "collapsed", "scrolled",
                        "outputId", "executionInfo"]:
                metadata.pop(key, None)
            metadata.pop("colab", None)
        illustration = metadata.get("workshop", {}).get("static_figure")
        if illustration:
            image_bytes = (ROOT / illustration).read_bytes()
            encoded = base64.b64encode(image_bytes).decode("ascii")
            alt = metadata["workshop"]["alt"]
            cell["source"] = [
                f"![{alt}](data:image/png;base64,{encoded})\n",
                "\n",
                "*Concept illustration — no drawing code is required.*\n",
            ]
        cells.append(cell)
    notebook["cells"] = cells
    metadata = notebook.setdefault("metadata", {})
    metadata.pop("widgets", None)
    metadata.pop("execution", None)
    metadata["colab"] = {
        "name": source_path.name, "provenance": [], "toc_visible": True
    }
    metadata["workshop"] = {
        "role": "participant",
        "reference_notebook": str(source_path.relative_to(ROOT)),
        "saved_computational_outputs": False,
    }
    return notebook

def main():
    destination = ROOT / "colab"
    destination.mkdir(exist_ok=True)
    for relative in SOURCES:
        source = ROOT / relative
        target = destination / source.name
        notebook = participant_copy(source)
        target.write_text(
            json.dumps(notebook, ensure_ascii=False, indent=1) + "\n",
            encoding="utf-8",
        )
        print(target.relative_to(ROOT))

if __name__ == "__main__":
    main()
