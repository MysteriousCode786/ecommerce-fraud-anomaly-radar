# 🚨 E-Commerce Fraud & Anomaly Detection Radar

A production-grade, hybrid Machine Learning and Risk Engineering system designed to monitor and catch operational risks, transactional anomalies, pricing manipulation, and system glitches in real-time.

ℹ️ **Live Dashboard URL:** https://ecommerce-fraud-anomaly-radar-fayy6xauqz2jhjiujnp5tq.streamlit.app/
---

## 🛠️ System Architecture & Framework
1. **Heuristics Layer:** Initial statistical baseline screening utilizing dynamic Interquartile Range (IQR) boundary thresholds.
2. **Advanced Feature Engineering:** Extraction of multi-variable metrics such as `Price_Discrepancy_Ratio` and `Amount_Deviation` to expose complex fraud vectors.
3. **Machine Learning Core:** Isolation Forest architecture with tuned hyperparameters optimized to surface continuous Anomaly Scores rather than rigid binary targets.
4. **Hybrid Cascade Queue:** High-risk anomalies are instantly flagged on the operational security radar, while borderline telemetry is routed to an automated validation queue to preserve business conversion health.

---

## 📊 Core Performance Metrics
- **Evaluated Datapoints:** 5,000 global orders
- **System Stability Index:** > 99% production-ready resilience
- **Identified Risk Telemetry:** ~1.70% baseline anomaly rate

---

## 🧰 Tech Stack & Environment
- **Core Analytics:** Python, Pandas, NumPy
- **Machine Learning Core:** Scikit-Learn (Isolation Forest)
- **Frontend Layer:** Streamlit Enterprise UI
- **Data Visualization:** Plotly Express Interactive Engine

---

## 🏃‍♂️ How to Run Locally

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/MysteriousCode786/ecommerce-fraud-anomaly-radar.git
   cd ecommerce-fraud-anomaly-radar
2. **Install Required Dependencies:**
   ```bash
   pip install -r requirements.txt
3. **Launch the Streamlit Dashboard:**
   ```bash
   streamlit run app.py