from django.shortcuts import render

def UserBasePage(request):
    user = request.session['username']
    print(user)
    return render(request,'users/userbase.html',{'user':user})

def userhome(request):
    return render(request,'users/userbase.html')

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

data=pd.read_csv(r"media\Real estate.csv",usecols=(2,3,4,5,6,7))
def graphs(request): 
    sns.histplot(data['Y house price of unit area'], kde=True)
    plt.title('Distribution of House Prices')
    plt.show()
    plt.figure(figsize=(10, 6))
    sns.scatterplot(x=data['X3 distance to the nearest MRT station'], y=data['Y house price of unit area'])
    plt.title('House Price vs. Distance to Nearest MRT Station')
    plt.xlabel('Distance to Nearest MRT Station')
    plt.ylabel('House Price per Unit Area')
    plt.show()
    plt.figure(figsize=(12, 8))
    corr_matrix = data.corr()
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', linewidths=0.5)
    plt.title('Correlation Matrix')
    plt.show()
features = data[['X2 house age', 'X3 distance to the nearest MRT station', 'X4 number of convenience stores', 'X5 latitude', 'X6 longitude']]
target = data['Y house price of unit area']

X_train, X_test, y_train, y_test = train_test_split(features, target, test_size=0.2, random_state=42)

model = LinearRegression()

model.fit(X_train, y_train)

y_pred = model.predict(X_test)
def model_values(request):
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    return render(request,'users/model_values.html',{'mse':mse,'r2':r2})


print("Coefficients:")
print(model.coef_)

print("Intercept:")
print(model.intercept_)
def predict(request):
    if request.method == 'POST':
        age = request.POST['houseAge']
        distance = request.POST['distanceMRT']
        convenience = request.POST['convenienceStores']
        latitude = request.POST['latitude']
        longitude = request.POST['longitude']
        new_data = {
            'X2 house age': [age],
            'X3 distance to the nearest MRT station': [distance],
            'X4 number of convenience stores': [convenience],
            'X5 latitude': [latitude],
            'X6 longitude': [longitude]
        }
        print(new_data)
        new_data_df = pd.DataFrame(new_data, columns=features.columns)
        new_predictions = model.predict(new_data_df)
        new_predictions=round(new_predictions[0],2)

        return render(request, 'users/prediction.html', {'prediction': new_predictions})
    return render(request,'users/prediction.html')