# Physics-Informed Neural Networks (PINNs) for Engineering PDEs — a fundamentals workshop

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NarjesMalekjani/PINN-PDE-Workshop/blob/main/colab/01_PINN_Concepts.ipynb)

A hands-on introduction to PINNs for participants with **no previous PINN experience**.
Basic Python and a first course in differential equations are enough. Everything runs in
Google Colab on a CPU; no installation is needed. Every line of code is commented.

## Modules

| # | Notebook | What you learn | Run time (Colab CPU) |
|---|---|---|---|
| 01 | [PINN concepts](01_Introduction/01_PINN_Concepts.ipynb) · [Colab](https://colab.research.google.com/github/NarjesMalekjani/PINN-PDE-Workshop/blob/main/colab/01_PINN_Concepts.ipynb) | neural-network recap, ANN vs PINN, automatic differentiation, backpropagation, PDE residual, loss terms, forward/inverse problems | < 1 min |
| 02 | [Forward PINN](02_Forward_Problem/02_Heat_Equation_Forward_PINN.ipynb) · [Colab](https://colab.research.google.com/github/NarjesMalekjani/PINN-PDE-Workshop/blob/main/colab/02_Heat_Equation_Forward_PINN.ipynb) | solve the 1-D heat equation without any measurements | ~1 min |
| 03 | [Inverse PINN](03_Inverse_Problem/03_Thermal_Diffusivity_Inverse_PINN.ipynb) · [Colab](https://colab.research.google.com/github/NarjesMalekjani/PINN-PDE-Workshop/blob/main/colab/03_Thermal_Diffusivity_Inverse_PINN.ipynb) | identify an unknown diffusion coefficient from 60 sensor values | ~1 min |
| 04 | [Collocation and sensors](04_Sampling_and_Sensitivity/04_Collocation_and_Sensor_Placement.ipynb) · [Colab](https://colab.research.google.com/github/NarjesMalekjani/PINN-PDE-Workshop/blob/main/colab/04_Collocation_and_Sensor_Placement.ipynb) | why sensor position matters; collocation vs measurement points | < 1 min |
| 05 | [Validation and failure](05_Validation_and_Limitations/05_PINN_Validation_and_Failure_Modes.ipynb) · [Colab](https://colab.research.google.com/github/NarjesMalekjani/PINN-PDE-Workshop/blob/main/colab/05_PINN_Validation_and_Failure_Modes.ipynb) | train with and without the initial condition; independent checks | ~2 min |

The notebooks in the module folders contain saved outputs for reading on GitHub.
The copies in **colab/** are identical but without outputs: open one, choose
**File → Save a copy in Drive**, and run the cells from top to bottom (**Shift + Enter**).
If you received a ZIP file, use **Colab → File → Upload notebook** and pick a file from **colab/**.

## The example problem

$$
\frac{\partial T}{\partial t}=\alpha\frac{\partial^2T}{\partial x^2},\qquad
T(x,0)=\sin(\pi x),\qquad T(0,t)=T(1,t)=0,\qquad 0\le x,t\le1,
$$

with the dimensionless coefficient $\alpha=0.2$ and the analytical solution
$T=\sin(\pi x)\,e^{-\alpha\pi^2t}$, which is used only to check the PINN.

## Concept figures

![ANN versus PINN](figures/01_ann_vs_pinn.png)
![Automatic differentiation and backpropagation](figures/02_ad_and_backprop.png)
![Training points and loss terms](figures/03_points_and_loss_terms.png)
![Forward and inverse problems](figures/04_forward_vs_inverse.png)

## For maintainers

Edit and execute the notebooks in the module folders, then run
`python scripts/build_colab_notebooks.py` to regenerate the participant copies in **colab/**
(see [scripts/README.md](scripts/README.md)). For a local installation see
[`requirements_local.txt`](requirements_local.txt).

## Key references

- Raissi, Perdikaris, Karniadakis, *J. Comput. Phys.* 378 (2019) 686–707.
- Karniadakis et al., *Physics-informed machine learning*, *Nat. Rev. Phys.* 3 (2021) 422–440.
- Baydin et al., *Automatic differentiation in machine learning: a survey*, *JMLR* 18 (2018) 1–43.
- Cai et al., *Physics-informed neural networks for heat transfer problems*, *J. Heat Transfer* 143 (2021) 060801.

The full reference list is at the end of Module 01.

## Licence and citation

MIT licence. If you reuse the material, please cite this repository and its author.
