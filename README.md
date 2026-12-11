# Physics-Informed Neural Networks for Engineering Applications

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NarjesMalekjani/PINN-PDE-Workshop/blob/main/colab/01_PINN_Concepts.ipynb)

An independent, practical learning resource introducing Physics-Informed Neural Networks (PINNs) for solving engineering partial differential equations (PDEs), using TensorFlow and Google Colab.

## What this repository contains

Five modules form a progressive learning path. Each module has a **GitHub reference notebook**
with saved outputs and a **Colab participant notebook** with no saved computational outputs.
Each notebook is self-contained and can run without opening another module first.

| Module | Read with results on GitHub | Run your own copy | Main content |
|---|---|---|---|
| 01 | [PINN Concepts](01_Introduction/01_PINN_Concepts.ipynb) | [Open in Colab](https://colab.research.google.com/github/NarjesMalekjani/PINN-PDE-Workshop/blob/main/colab/01_PINN_Concepts.ipynb) | Concept diagrams, the heat equation, collocation points, forward and inverse problems |
| 02 | [Forward Heat Equation](02_Forward_Problem/02_Heat_Equation_Forward_PINN.ipynb) | [Open in Colab](https://colab.research.google.com/github/NarjesMalekjani/PINN-PDE-Workshop/blob/main/colab/02_Heat_Equation_Forward_PINN.ipynb) | Train a TensorFlow PINN and compare its field with the analytical solution |
| 03 | [Inverse Thermal Diffusivity](03_Inverse_Problem/03_Thermal_Diffusivity_Inverse_PINN.ipynb) | [Open in Colab](https://colab.research.google.com/github/NarjesMalekjani/PINN-PDE-Workshop/blob/main/colab/03_Thermal_Diffusivity_Inverse_PINN.ipynb) | Use synthetic measurements to estimate one unknown PDE coefficient |
| 04 | [Sampling and Sensor Placement](04_Sampling_and_Sensitivity/04_Collocation_and_Sensor_Placement.ipynb) | [Open in Colab](https://colab.research.google.com/github/NarjesMalekjani/PINN-PDE-Workshop/blob/main/colab/04_Collocation_and_Sensor_Placement.ipynb) | Explore analytical sensitivity and compare collocation layouts |
| 05 | [Validation and Limitations](05_Validation_and_Limitations/05_PINN_Validation_and_Failure_Modes.ipynb) | [Open in Colab](https://colab.research.google.com/github/NarjesMalekjani/PINN-PDE-Workshop/blob/main/colab/05_PINN_Validation_and_Failure_Modes.ipynb) | Compare analytical fields and define a reusable validation helper |

## How to use

### Read the examples on GitHub

Choose **Read with results on GitHub** in the table above to see the explanations,
saved figures and example results. No execution is needed to read this version.

### Work through a module in Google Colab

1. Choose **Open in Colab** for the module you want to explore.
2. Select **File → Save a copy in Drive** if you want to keep your own working copy.
3. Click **Connect** and use a Python CPU runtime.
4. Read the explanations and run the code cells in order, using the play button or **Shift + Enter**.
5. Inspect the plots and values produced by your run. After reading the module, you can also use **Runtime → Run all**.
6. Change an experiment setting and rerun from that section onward, including training and evaluation when applicable.

**What you see when you open Colab:** explanations, complete runnable code and the two
static concept diagrams in Module 01. Training logs, computed plots and numerical estimates are absent and appear as you execute
the relevant cells. Historical reference-result previews are omitted from this version.

The concept diagrams **Data-driven vs PINN** and **Forward vs Inverse** are supplied as
illustrations. Participants do not need to run or edit the code that drew them.

No local Python or TensorFlow installation is needed for a hosted Colab runtime.
The first code cell checks the required packages and installs a missing package if necessary.

### Open a downloaded notebook

If you received the workshop as a ZIP, open **Colab → File → Upload notebook** and select
one notebook from the **colab/** folder. Each file contains everything needed for that module,
including its static illustrations.

GitHub-backed Colab links require access to the repository. If the repository is private
and a participant cannot open it, share the participant notebook file directly.

## Running locally (optional)

For a local Jupyter environment, see [`requirements_local.txt`](requirements_local.txt). Google Colab users do not need this file.

## Scientific example

The forward and inverse notebooks use the one-dimensional transient heat equation

$$
T_t = \alpha T_{xx},
\qquad 0\leq x\leq 1,\quad 0\leq t\leq 1,
$$

with initial and boundary conditions

$$
T(x,0)=\sin(\pi x),\qquad T(0,t)=T(1,t)=0.
$$

Here, position, time and temperature are normalized, and the code variable $\alpha=0.20$ is a dimensionless diffusion coefficient. It is not a diffusivity in SI units without a specified dimensional scale.

For this illustrative problem, the analytical solution is

$$
T(x,t)=\sin(\pi x)\exp(-\alpha\pi^2t).
$$

Synthetic measurements are generated from this analytical solution in the inverse notebook, so parameter-recovery errors can be evaluated against a known reference. These demonstrations are educational examples, not claims of general PINN performance.

## Selected visualizations

### Learning architectures
![Data-driven and physics-informed learning](figures/01_data_driven_vs_pinn.png)

### Heat-transfer field
![Analytical heat-equation temperature field](figures/02_heat_equation_reference.png)

### Collocation sampling
![Interior collocation points](figures/03_collocation_points.png)

### Forward and inverse problems
![Forward and inverse PINN problems](figures/04_forward_vs_inverse.png)

### Sensor sensitivity
![Thermal diffusivity sensitivity and sensor locations](figures/05_sensor_sensitivity.png)

## Reproducibility and saved results

- The five module folders contain reference notebooks with saved computational outputs.
- The **colab/** folder contains the corresponding participant notebooks: complete code, empty outputs and no precomputed result previews.
- The two concept diagrams in Module 01 are static illustrations in both versions.
- Modules 02 and 03 train PINNs. Module 04 explores analytical sensitivity and sampling. Module 05 compares analytical fields and defines a validation helper.
- Historical integrated-workshop comparisons are separately labelled as recorded reference material. Modules 04 and 05 do not reproduce those older training experiments.
- For the exact checks performed on this package, see **PACKAGE_VALIDATION.json**.
- After editing or executing a reference notebook, maintainers can regenerate the participant copies with **python scripts/build_colab_notebooks.py**. See [maintenance notes](scripts/README.md).

## Repository structure

```text
PINN-PDE-Workshop/
├── README.md
├── LICENSE
├── .gitignore
├── requirements_local.txt
├── 01_Introduction/
├── 02_Forward_Problem/
├── 03_Inverse_Problem/
├── 04_Sampling_and_Sensitivity/
├── 05_Validation_and_Limitations/
├── colab/                 # Participant copies, no saved computational outputs
├── scripts/               # Maintainer utility
├── figures/
├── results/
├── slides/
└── resources/
```

## Citation and reuse

This repository is intended as an educational resource. If you reuse the notebooks or figures, please cite the repository URL and acknowledge the author. See the MIT license for reuse terms.


## Recorded Colab run snapshots

The following plots are taken from the previously executed integrated notebook and are provided as reference evidence. See [`results/validated_colab_run.md`](results/validated_colab_run.md) for numerical values and provenance.

### Forward PINN
![Previously recorded forward PINN result](results/validated_forward_pinn_comparison.png)

### Inverse PINN
![Previously recorded inverse PINN result](results/validated_inverse_pinn_result.png)

### Sampling and sensitivity comparisons
![Previously recorded sensitivity comparison](results/validated_sensitivity_comparison.png)

### Why the initial condition matters
![Previously recorded initial-condition ablation](results/validated_initial_condition_ablation.png)
