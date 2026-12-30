![Banner](1798646767051.jpg)

# 🛡️ AI Banking Fraud Prevention & Detection System

## 📌 Project Overview
This project uses **Machine Learning (Random Forest Classifier)** to detect fraudulent banking transactions in real time. Based on transaction behavior—such as transaction amount, timing (day vs. night), and device type—the model calculates a **Fraud Risk Score (%)** and triggers an automated security response to protect customer accounts.

---

## ⚙️ How It Works
The system analyzes three key behavioral indicators:
1. **Transaction Amount (`Amount_INR`):** Flags unusually high-value transfers.
2. **Transaction Timing (`Is_Night_Txn`):** Monitors late-night activity (`1` = Night, `0` = Day).
3. **Device Recognition (`New_Device`):** Identifies logins from unrecognized devices (`1` = New Device, `0` = Regular Device).

### 🚨 Automated Security Actions
Based on the predicted fraud probability, the system takes one of three actions:
* **Risk ≥ 75%:** `BLOCK Transaction & Freeze Account`
* **Risk 40% – 74%:** `HOLD & Send Extra OTP`
* **Risk < 40%:** `APPROVE Transaction Safely`

---

## 🛠️ Technologies & Libraries Used
* **Python 3**
* **Pandas:** Data structuring and manipulation
* **Scikit-Learn:** Random Forest Classifier model training and risk prediction
* **Matplotlib:** Visualizing transaction security actions via bar charts

---

## 🚀 How to Run the Project
1. Ensure Python 3 is installed along with the required libraries:
   ```bash
   pip install pandas matplotlib scikit-learn
   ```
2. Run the script:
   ```bash
   python bank_fraud_detection.py
   ```

---

## 👩‍💻 Author
**Akanksha**  
*Post Graduate Diploma in Data Science & Machine Learning*

