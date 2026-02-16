data=[
    ['study_hours','attendance','result'],
    [2,60,0],
    [3,65,0],
    [4,70,0],
    [5,80,1],
    [5,90,1]
]
import csv
import pandas as pd
from sklearn.model_selection  import train_test_split
from sklearn.metrics import accuracy_score,classification_report
from sklearn.linear_model import LogisticRegression


with open("student_data.csv","w",newline="") as file:
    writer=csv.writer (file) 
    writer.writerows(data) 


data=pd.read_csv("student_data.csv")
x=data[['study_hours','attendance']]
y=data['result']


x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)


mod=LogisticRegression()
mod.fit(x_train,y_train)
Y_pred=mod.predict([[5,54]])
print(Y_pred)

print("Accracy:",accuracy_score(y_test,Y_pred))
print("classification report:\n",classification_report(y_test,Y_pred))

study_hours=float(input("Enter the study hours:"))
attendance=float(input("Enter the attendance:"))

prediction=mod.predict([[study_hours,attendance]])

if prediction==0:
    print("You fail")
else:
    print("you pass the exam")

