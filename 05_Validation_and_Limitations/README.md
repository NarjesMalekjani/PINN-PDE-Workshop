# PINN validation and limitations

[Read the reference notebook with saved outputs](05_PINN_Validation_and_Failure_Modes.ipynb)

**Open in Colab** opens a participant copy without saved computational outputs. Run its code cells from top to bottom to generate your own results.

An analytical illustration of why the initial condition matters, plus a reusable helper for PDE, initial-condition, boundary-condition and field checks.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NarjesMalekjani/PINN-PDE-Workshop/blob/main/colab/05_PINN_Validation_and_Failure_Modes.ipynb)

## Recorded result preview

Recorded comparison demonstrating the role of the initial-condition constraint.

![Recorded result preview](results/validated_initial_condition_ablation.png)

This is a historical reference from a previous integrated Colab run. The reference notebook above also contains outputs from its own execution.

**Module scope:** this notebook contrasts analytical fields and defines a validation helper. It does not train the historical initial-condition ablation shown above.
