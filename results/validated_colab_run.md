# Recorded Colab benchmark results

These values were transcribed from the saved outputs of a previously executed integrated workshop notebook supplied in this project conversation. They are **recorded results from that Colab run**, not fresh executions performed during assembly of this public package.

## Forward problem
- Analytical reference: one-dimensional transient heat equation.
- Recorded forward relative L2 error: 2.616e-03 (0.2616%).

## Inverse problem
- True thermal diffusivity: 0.200000.
- Estimated thermal diffusivity: 0.199780.
- Recorded relative parameter error: 0.11%.
- Recorded inverse-field relative L2 error: 1.620e-03.

## Recorded automated comparison

| Case | Estimated alpha | Parameter error | Field relative L2 | Independent PDE RMSE |
|---|---:|---:|---:|---:|
| Baseline | 0.19978 | 0.11% | 7.871e-03 | 1.234e-02 |
| Noisy sensors (noise std 0.03) | 0.19842 | 0.79% | 1.111e-02 | 2.060e-02 |
| Five informative measurements | 0.19914 | 0.43% | 3.669e-03 | 2.116e-02 |
| Measurements near boundaries | 0.25923 | 29.61% | 1.502e-01 | 1.307e-02 |
| Poor initial guess | 0.20391 | 1.96% | 1.528e-02 | 1.046e-02 |
| Very sparse collocation (20 points) | 0.21128 | 5.64% | 8.652e-03 | 8.648e-02 |

## Initial-condition ablation

| Case | Optimized loss | Field relative L2 | IC RMSE | PDE RMSE |
|---|---:|---:|---:|---:|
| IC included | 2.239e-04 | 3.557e-03 | 9.789e-04 | 1.544e-02 |
| IC removed | 3.456e-06 | 1.007e+00 | 7.103e-01 | 1.616e-03 |

Removing the initial condition increased the recorded field error by a factor of about 283 and the IC RMSE by a factor of about 726. The no-IC model had a lower optimized loss because it minimized fewer constraints; the two objectives are not directly comparable.

## Interpretation cautions
- Five informative measurements were sufficient for this particular synthetic one-parameter example and sensor layout. This is not a general claim that fewer measurements are better.
- Sensor placement affected identifiability strongly in this example.
- The poor-initial-guess case eventually recovered the parameter within the recorded training budget, but required more optimization steps than baseline.
- These results are illustrative. Re-run the standalone notebooks to obtain fresh results in the current runtime.


## Relationship to the standalone participant notebooks

These are historical results from the integrated notebook. The standalone Module 04
explores analytical sensitivity and sampling; Module 05 compares analytical fields and
defines a reusable validation helper. Running those modules does not retrain the
historical comparison cases or initial-condition ablation shown here.
Participant notebooks omit these recorded figures and precomputed numerical summaries.
