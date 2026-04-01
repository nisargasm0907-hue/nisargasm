import pandas as pd
from xgboost import XGBRegressor

print("🏠 House Price Prediction (XGBoost Model)")

# ========== LOAD DATA ==========
try:
    data = pd.read_csv("C:\\Users\\family\\Desktop\\tojo\\data.csv")
    print(" Dataset loaded successfully!")
except:
    print("ppython Error: data.csv not found!")
    exit()

# ========== PREPARE DATA ==========
# Change column names if using Kaggle dataset
X = data[['area', 'bedrooms']]
y = data['price']

# ========== TRAIN MODEL ==========
model = XGBRegressor(n_estimators=100, learning_rate=0.1)
model.fit(X, y)

print("✅ Model trained successfully!")

# ========== USER INPUT ==========
print("\nEnter property details:")

sqft = int(input("Enter square feet: "))
rooms = int(input("Enter number of rooms: "))

# ========== PREDICTION ==========
prediction = model.predict([[sqft, rooms]])

print("\n💰 Estimated Price: ₹", int(prediction[0]))
