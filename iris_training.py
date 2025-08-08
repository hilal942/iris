import joblib
model=joblib.load("iris_model.pkl")
getsepallength=float(input("enter sepel length:"))
getsepalwidth=float(input("enter sepal width:"))
getpetallength=float(input("enter petal length:"))
getpetalwidth=float(input("enter petal width:"))
print(model.predict([[getsepallength,getsepalwidth,getpetallength,getpetalwidth]]))