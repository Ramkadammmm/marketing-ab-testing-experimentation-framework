"""
A/B Testing & Statistical Experimentation Engine
Calculates Hypothesis Tests (Z-test for proportions, T-test for revenue), P-values, 95% Confidence Intervals, and Statistical Power.
"""

import os
import sys
import pandas as pd
import numpy as np
from scipy import stats

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from data.generate_ab_test_data import generate_ab_test_dataset

class ABTestExperimentationEngine:
    def __init__(self, alpha=0.05):
        self.alpha = alpha

    def evaluate_experiment(self, df):
        print(f"--- Running A/B Test Statistical Evaluation (Significance Level alpha = {self.alpha}) ---")
        
        control = df[df['variant'] == 'Control (Original UX)']
        treatment = df[df['variant'] == 'Treatment (New AI Ad/UX)']
        
        n_ctrl = len(control)
        n_trt = len(treatment)
        
        conv_ctrl = control['converted'].sum()
        conv_trt = treatment['converted'].sum()
        
        cvr_ctrl = conv_ctrl / n_ctrl
        cvr_trt = conv_trt / n_trt
        
        # Absolute and Relative Lift
        abs_lift = cvr_trt - cvr_ctrl
        rel_lift_pct = (abs_lift / cvr_ctrl) * 100
        
        # Two-Sample Z-Test for Proportions
        p_pooled = (conv_ctrl + conv_trt) / (n_ctrl + n_trt)
        se_pooled = np.sqrt(p_pooled * (1 - p_pooled) * (1/n_ctrl + 1/n_trt))
        z_stat = (cvr_trt - cvr_ctrl) / se_pooled
        p_value = 2 * (1 - stats.norm.cdf(abs(z_stat)))
        
        # 95% Confidence Interval for Absolute Lift
        se_diff = np.sqrt((cvr_ctrl * (1 - cvr_ctrl) / n_ctrl) + (cvr_trt * (1 - cvr_trt) / n_trt))
        margin_of_error = stats.norm.ppf(1 - self.alpha / 2) * se_diff
        ci_lower = abs_lift - margin_of_error
        ci_upper = abs_lift + margin_of_error
        
        # Revenue per User (ARPU) T-Test
        arpu_ctrl = control['booking_value_usd'].mean()
        arpu_trt = treatment['booking_value_usd'].mean()
        t_stat_rev, p_val_rev = stats.ttest_ind(treatment['booking_value_usd'], control['booking_value_usd'], equal_var=False)
        
        results = {
            'Metric': ['Sample Size (Users)', 'Conversions', 'Conversion Rate (%)', 'Absolute Lift (%)', 
                       'Relative Lift (%)', 'Z-Score', 'P-Value (Z-Test)', '95% CI Lower', '95% CI Upper',
                       'Statistically Significant?', 'ARPU ($)', 'ARPU P-Value'],
            'Control': [n_ctrl, conv_ctrl, f"{cvr_ctrl*100:.2f}%", '-', '-', '-', '-', '-', '-', '-', f"${arpu_ctrl:.2f}", '-'],
            'Treatment': [n_trt, conv_trt, f"{cvr_trt*100:.2f}%", f"{abs_lift*100:+.2f}%", f"{rel_lift_pct:+.2f}%",
                          f"{z_stat:.4f}", f"{p_value:.6e}", f"{ci_lower*100:+.2f}%", f"{ci_upper*100:+.2f}%",
                          'YES (p < 0.05)' if p_value < self.alpha else 'NO', f"${arpu_trt:.2f}", f"{p_val_rev:.6e}"]
        }
        
        res_df = pd.DataFrame(results)
        return res_df

if __name__ == '__main__':
    data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')
    data_path = os.path.join(data_dir, 'ab_test_experiment_logs.csv')
    
    if not os.path.exists(data_path):
        df = generate_ab_test_dataset(50000)
        df.to_csv(data_path, index=False)
    else:
        df = pd.read_csv(data_path)
        
    engine = ABTestExperimentationEngine(alpha=0.05)
    results = engine.evaluate_experiment(df)
    
    results_path = os.path.join(data_dir, 'ab_test_statistical_summary.csv')
    results.to_csv(results_path, index=False)
    print("\n--- A/B Test Statistical Evaluation Results ---")
    print(results.to_string(index=False))
