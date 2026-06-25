from sklearn.linear_model import LogisticRegression
import numpy as np

X = np.array([[1], [2], [3], [4], [5], [6], [7], [8]])
y = np.array([0, 0, 0, 1, 1, 1, 1, 1])

model = LogisticRegression()
model.fit(X, y)

hours = float(input("Enter study hours: "))

prediction = model.predict([[hours]])

if prediction[0] == 1:
    print("Prediction: Student may PASS")
else:
    print("Prediction: Student may FAIL")