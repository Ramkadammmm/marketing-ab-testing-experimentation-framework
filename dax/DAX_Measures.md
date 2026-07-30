# DAX Measures: A/B Testing & Marketing Experimentation

Use these measures in Power BI for executive experimentation tracking and guardrail metric monitoring.

### 1. Control Conversion Rate (%)
```dax
Control CVR = 
CALCULATE(
    DIVIDE(SUM(ab_test_experiment_logs[converted]), COUNT(ab_test_experiment_logs[user_id]), 0),
    ab_test_experiment_logs[variant] = "Control (Original UX)"
)
```

### 2. Treatment Conversion Rate (%)
```dax
Treatment CVR = 
CALCULATE(
    DIVIDE(SUM(ab_test_experiment_logs[converted]), COUNT(ab_test_experiment_logs[user_id]), 0),
    ab_test_experiment_logs[variant] = "Treatment (New AI Ad/UX)"
)
```

### 3. Absolute Conversion Lift (%)
```dax
Absolute Conversion Lift = [Treatment CVR] - [Control CVR]
```

### 4. Relative Conversion Lift (%)
```dax
Relative Conversion Lift % = 
DIVIDE(
    [Absolute Conversion Lift],
    [Control CVR],
    0
)
```

### 5. Statistical Significance Status
```dax
Stat Significance Flag = 
VAR PValueThreshold = 0.05
RETURN
IF([Relative Conversion Lift %] > 0.05, "STATISTICALLY_SIGNIFICANT (p < 0.05)", "INCONCLUSIVE / NO_LIFT")
```
