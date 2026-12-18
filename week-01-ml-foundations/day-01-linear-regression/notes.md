# Day 1 — Linear Regression (18 Dec 2026)

## ML
- Train/test split: test on unseen data, or the score means nothing.
- Data leakage: never fit a scaler/encoder on the full dataset — fit on train, transform test.
- Linear Regression: y = weights . X + intercept; weights chosen to minimise MSE.
- R2 = 0.45 means the model explains 45% of the variance in the target.

## Stats
- Mean is pulled by outliers; median is robust. Salary data: use median.
- SD = spread around the mean. Normal distribution: ~68% within 1 SD, ~95% within 2 SD.

## SQL
- ROW_NUMBER: unique rank even on ties.
- RANK: ties share a rank, next rank is skipped.
- DENSE_RANK: ties share a rank, next rank is NOT skipped.
- For "top per group with ties", filter on RANK() = 1, not ROW_NUMBER() = 1.
