import pandas as pd

df = pd.read_csv("dataset/heart.csv")


X = df.drop("target", axis=1)

y = df["target"]


from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


from sklearn.linear_model import LogisticRegression

model = LogisticRegression(max_iter=10000)

model.fit(X_train, y_train)


predictions = model.predict(X_test)

from sklearn.metrics import accuracy_score

accuracy = accuracy_score(y_test, predictions)

print("Accuracy:", accuracy)



from sklearn.svm import SVC

svm = SVC()

svm.fit(X_train, y_train)

pred = svm.predict(X_test)

print("SVM:", accuracy_score(y_test,pred))



from sklearn.ensemble import RandomForestClassifier

rf = RandomForestClassifier()

rf.fit(X_train,y_train)

pred = rf.predict(X_test)

print("RF:",accuracy_score(y_test,pred))



from sklearn.metrics import classification_report

print(classification_report(y_test, pred))

from sklearn.metrics import confusion_matrix

print(confusion_matrix(y_test, pred))

import joblib

joblib.dump(rf, "heart_model.pkl")
print("Model saved successfully!")

print(df.columns)