weight = float(input("Enter weight in kg:"))
height = float(input("Enter height in meters:"))
bmi = weight/(height **2)
if bmi < 18.5:
    category = "Underweight"
elif bmi < 25:
    category = "Normal"
elif bmi < 30:
    category = "Obese"
print("BMI:", bmi)
print("Category:", category)