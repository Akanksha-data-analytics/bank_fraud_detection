import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier

# 1. Bank Transaction Dataset
data = {
    'Txn_ID': ['TXN01', 'TXN02', 'TXN03', 'TXN04', 'TXN05', 'TXN06', 'TXN07', 'TXN08'],
    'Amount_INR': list((500, 85000, 1200, 45000, 95000, 300, 25000, 1500)),
    'Is_Night_Txn': list((0, 1, 0, 1, 1, 0, 0, 0)),  # 1 = Night transaction, 0 = Day transaction
    'New_Device': list((0, 1, 0, 0, 1, 0, 1, 0)),    # 1 = New device, 0 = Regular device
    'Is_Fraud': list((0, 1, 0, 0, 1, 0, 1, 0))       # 1 = Fraud, 0 = Legitimate
}

df = pd.DataFrame(data)

# 2. Train the AI (Random Forest) Model
X = df[['Amount_INR', 'Is_Night_Txn', 'New_Device']]
y = df['Is_Fraud']

model = RandomForestClassifier(n_estimators=10, random_state=42)
model.fit(X, y)

# 3. Calculate Fraud Risk (%) for Each Transaction
df['Fraud_Risk_%'] = (model.predict_proba(X)[:, 1] * 100).round(0)

# 4. Automated Bank Security Action
def bank_security_action(risk):
    if risk >= 75:
        return "BLOCK Transaction & Freeze Account"
    elif risk >= 40:
        return "HOLD & Send Extra OTP"
    else:
        return "APPROVE Transaction Safely"

df['Bank_Action'] = df['Fraud_Risk_%'].apply(bank_security_action)

print("--- AI Banking Fraud Prevention Report ---")
print(df[['Txn_ID', 'Amount_INR', 'Fraud_Risk_%', 'Bank_Action']])

# 5. Visualize Security Actions
action_counts = df['Bank_Action'].value_counts()
plt.figure(figsize=(8, 4))
action_counts.plot(kind='bar', color=['#2E7D32', '#D32F2F', '#F57C00'])
plt.title("Bank Fraud Prevention & Security Actions")
plt.ylabel("Number of Transactions")
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()
