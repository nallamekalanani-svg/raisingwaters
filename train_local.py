import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import GradientBoostingClassifier
import joblib

print("Loading dataset inside your laptop...")
dataset = pd.read_excel('flood dataset.xlsx')

feature_cols = ['Temp', 'Humidity', 'Cloud Cover', 'ANNUAL', 'avgjune']
X = dataset[feature_cols].values  
y = dataset['flood'].values  

for i in range(X.shape[1]):
    q1, q3 = np.percentile(X[:, i], [25, 75])
    iqr = q3 - q1
    X[:, i] = np.clip(X[:, i], q1 - 1.5*iqr, q3 + 1.5*iqr)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=10)

sc = StandardScaler()
X_train = sc.fit_transform(X_train)

print("Training a fresh model matching your laptop's software version...")
model = GradientBoostingClassifier(random_state=42)
model.fit(X_train, y_train)

# కొత్తగా మీ లాప్‌టాప్ వర్షన్‌కి తగ్గట్లు సేవ్ చేస్తున్నాం
joblib.dump(model, 'floods.save')
joblib.dump(sc, 'transform.save')
print("Done! Brand new compatible model files generated successfully!")