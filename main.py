import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

# 1. LOAD THE DATA
# We load the CSV file you just created
df = pd.read_csv("materials_data.csv")

# 2. SELECT FEATURES (Inputs) AND TARGET (Output)
# We will use Formation Energy and Exfoliation Energy to predict Band Gap
# We are dropping 'Material' and 'Symmetry' for now because they are text (strings).
# (To use text, we would need 'One-Hot Encoding', but let's keep it simple for version 1)

X = df[['Formation Energy (eV)', 'Exfoliation Energy (meV/atom)']]  # Features
y = df['Band Gap (eV)']                                            # Target

# 3. SPLIT DATA
# 80% for training, 20% for testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. TRAIN THE MODEL
print("Training the Random Forest model...")
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 5. EVALUATE (Test how smart it is)
predictions = model.predict(X_test)
mse = mean_squared_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("--------------------------------------")
print(f"Model Accuracy (R2 Score): {r2:.4f}")
print(f"Mean Squared Error: {mse:.4f}")
print("--------------------------------------")

# 6. SAVE THE MODEL
# We "pickle" the model to save it as a file
with open('bandgap_model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("Success! Model saved as 'bandgap_model.pkl'")