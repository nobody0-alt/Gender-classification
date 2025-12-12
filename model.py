import sklearn
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
import os 

X = [[181, 80, 44], [177, 70, 43], [160, 60, 38], [154, 54, 37], [166, 65, 40],
     [190, 90, 47], [175, 64, 39],
     [177, 70, 40], [159, 55, 37], [171, 75, 42], [181, 85, 43]]

Y = ['male', 'male', 'female', 'female', 'male', 'male', 'female', 'female',
     'female', 'male', 'male']

def model(X, y):
    clf1 = DecisionTreeClassifier()
    clf2 = LogisticRegression()
    clf3 = RandomForestClassifier()

    clf1.fit(X, y)
    clf2.fit(X, y)
    clf3.fit(X, y)

    prediction = list(list(int(input('enter 1. height,  2.weight,  3. shoe_size'))))

    dt = print(f'Accuracy of Decision Tree Classifier : , {clf1.predict(prediction)} /n')
    lgr = print(f'Accuracy of Logistic Regression:, {clf2.predict(prediction)} /n')
    rfc = print(f'Accuracy pf Random Forest Classifier :, {clf3.predict(prediction)} ')

    return dt, lgr, rfc 

