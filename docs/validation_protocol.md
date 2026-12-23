# Validation protocol

1. Validate unique ISO3–year keys. Select complete rows on the fixed nine predictors and the outcome. Apply a single natural log to positive GDP. No learned imputation, global scaling, outlier filtering or feature selection occurs.
2. Sort by ISO3 and year. Use unshuffled GroupKFold on ISO3 for five outer folds. Historical test sizes were 253, 253, 252, 252 and 252. A location contributes to one test fold only.
3. Within each outer training set, use four grouped folds. Fit the Ridge scaler inside the training pipeline. Choose alpha from 0.001, 0.01, 0.1, 1, 10 and 100. For XGBoost, draw 30 parameter combinations with seed 5101 from the grid in hengin.py. Use CPU hist trees, one thread and no early stopping.
4. Minimize the mean of location-specific mean absolute errors on combined inner predictions. Refit on all outer training rows and score outer predictions once. A training-mean benchmark uses the same outer folds.
5. Pool outer predictions and average absolute error first within each location and then across locations. The historical uncertainty analysis resampled paired location errors 2,000 times with seed 5102. It conditions on fitted models and excludes refit uncertainty.

## Model interpretation

For each held-out row, the fitted booster returns TreeSHAP values. Contributions plus the base value must reconstruct the prediction within floating-point tolerance. The output gives mean absolute contributions by row and by equally weighted location. The GDP output key uses the input column name and represents **logged** GDP. Contributions explain fitted predictions. They cannot identify causal effects.

Historical time splits deliberately allowed the same locations across years. Their scores address a separate question. Source revisions and common modeling inputs may still induce dependence across countries.
