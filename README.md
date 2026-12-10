# Physics-Informed Neural Networks for Engineering Applications

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NarjesMalekjani/PINN-PDE-Workshop/blob/main/01_Introduction/01_PINN_Concepts.ipynb)

An independent, practical learning resource introducing Physics-Informed Neural Networks (PINNs) for solving engineering partial differential equations (PDEs), using TensorFlow and Google Colab.

## What this repository contains

Five self-contained notebooks form a progressive learning path. Each notebook can be opened and run independently in Google Colab; no notebook depends on variables or files created by another notebook. Each technical module also includes a clearly labelled recorded-result preview so that readers can inspect representative outputs directly on GitHub.

| Module | Notebook | Main content |
|---|---|---|
| 01 | [PINN Concepts](01_Introduction/01_PINN_Concepts.ipynb) | Data-driven vs physics-informed learning, PDE residuals, collocation points, forward and inverse problems |
| 02 | [Forward Heat Equation](02_Forward_Problem/02_Heat_Equation_Forward_PINN.ipynb) | PINN formulation, automatic differentiation, sampling, training, analytical validation |
| 03 | [Inverse Thermal Diffusivity](03_Inverse_Problem/03_Thermal_Diffusivity_Inverse_PINN.ipynb) | Sparse temperature measurements and identification of an unknown physical parameter |
| 04 | [Collocation and Sensor Placement](04_Sampling_and_Sensitivity/04_Collocation_and_Sensor_Placement.ipynb) | Sampling strategies, sensitivity maps, and measurement placement |
| 05 | [Validation and Limitations](05_Validation_and_Limitations/05_PINN_Validation_and_Failure_Modes.ipynb) | Independent residual checks, physical constraints, and common failure modes |

## How to use

1. Open a notebook from the table above.
2. Click its **Open in Colab** badge.
3. In Colab, choose **File → Save a copy in Drive**.
4. Select **Runtime → Run all** to reproduce the notebook.
5. Change the clearly labelled experiment controls and rerun the relevant sections.

A standard Google Colab CPU runtime is sufficient for the introductory examples. No local Python or TensorFlow installation is required.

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

- The notebooks contain executable code and explanatory Markdown.
- The Introduction notebook includes rendered outputs for its conceptual plots.
- `results/validated_colab_run.md` documents numerical results saved from a previous successful Colab execution of the integrated heat-equation example.
- Saved benchmark results are clearly identified as a recorded run; they are not automatically represented as outputs from every standalone notebook.
- For a fresh reproduction, run each notebook from top to bottom in Colab.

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
