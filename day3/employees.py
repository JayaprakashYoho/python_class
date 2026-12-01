import pandas as pd
df = pd.read_csv("employees.csv")

Chennai = df.loc[df["city"] == "Chennai","name"]
print ("Chennai:",",".join(Chennai))

high_salary = df[df["salary"]>50000]
it_emp = df[df["department"]=="IT"]


print("Salary above 50000:",len(high_salary),"employees")
print("IT department:",",".join(it_emp["name"]))
