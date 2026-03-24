"""set-b"""
""" 1 st question"""

""" Create a list of 10 integers. Display the list, find the maximum and minimum values.*"""
"""
numbers = [1,2,3,4,5,6,7,8,9,10]

print("list:",numbers)
print("mmax:",max(numbers))
print("min:",min(numbers))
"""

"""Perform list slicing to display the first five elements and the last three elements of the list."""
"""
print("first five numbers:",numbers[:5])
print("last three numbers:",numbers[-3:])
"""


"""Create a tuple from the above list and demonstrate that tuples are immutable"""
"""
num_tuple = tuple(numbers)
print("tuple:",num_tuple)
"""

"""Create a dictionary with at least 5 key–value pairs of your choice. Display all keys and values separately"""
"""
student = {"name":"shravan","age":"19","course":"bcom-ca","marks":"85","city":"chennai"}
print("key:",student.keys())
print("values:",student.values())
"""
"""Write expressions using arithmetic operators and display their results."""
"""
a = 10
b = 3

print("add:",a+b)
print("sub:",a-b )
print("mult:",a*b)
print("divsion:",a/b)
print("floor div:",a//b)
print("moduluous:",a%b)
print("exponent:",a**b)
"""

"""
2)
a) Write a Python program to generate the Fibonacci series up to n terms using recursion. Take input from the user. (10 Marks)
"""

"""
def Fibonacci(n):
        if n <= 1:
            return n
        else:
            return Fibonacci(n-1)+Fibonacci(n-2)
    
terms = int(input("enter tne number"))
for i in range(terms):
    print(fibonacci(i), end=" ")
        """
        
"""
Write a Python program to calculate the factorial of a given number. Take input from the user and display the result"""

"""
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)

num = int(input("Enter a number: "))
print("Factorial:", factorial(num))
"""

"""
Using the Credit Card Fraud Detection dataset (creditcard.csv), write a Python program to perform the following tasks. (Each task carries 4 marks):

a) Import the necessary packages (NumPy, Pandas, Matplotlib) and read the credit card dataset from a CSV file into a DataFrame."""

 
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import seaborn as sns

df = pd.read_csv(r"C:\Users\Asus\Desktop\Housing.csv")
print(df.head)


"""
b)Display the first 5 rows, last 5 rows, shape of the dataset, and generate descriptive statistics for all numerical columns."""
"""
print(df.head)
print(df.tail)
print("shape:",df.shape)
print(df.describe)

"""

"""c) Create a bar plot to show the number of Fraud (Class = 0) and Not Fraud (Class = 1) transactions. Add appropriate title and axis labels."""
"""
df['Class'].value_counts().plot(kind='bar')
plt.title("Fraud vs Not Fraud Transactions")
plt.xlabel("Class (0=Not Fraud, 1=Fraud)")
plt.ylabel("Count")
plt.show()
"""
 
"""d)Create a histogram for the ‘Amount’ column and format the chart with proper title, axis labels, and grid."""
"""
df["Amount"].ploy(kind="hist",bins=50,grid=True)
plt.title("Transaction Amount Distribution")
plt.xlabel("Amount")
plt.ylabel("Frequency")
plt.show()
"""


"""e) Create a boxplot to compare the distribution of transaction ‘Amount’ between Fraud and Not Fraud transactions with proper chart formatting."""
"""
df.boxplot(coloum="amount,by="class)
plt.title("Amount Distribution by Fraud/Not Fraud")
plt.xlabel("Class")
plt.ylabel("Amount")
plt.show()
"""



"""   4)
Using the Housing dataset (housing.csv), write a Python program to perform the following tasks:"""

"""a) Import the necessary packages (NumPy, Pandas, Matplotlib) and read the housing dataset from a CSV file into a DataFrame."""

"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

"""
df  = pd.read_csv(r"C:\Users\Asus\Desktop\Housing.csv")

""""b) Identify the types of data (Nominal, Ordinal, Scale, Ratio) present in the dataset. Calculate the mean, median, and mode for the ‘price’ column."""
"""
print(df.dtypes)
"""

"""  c) Compute the following measures of variability for the ‘price’ column – Range, Inter-Quartile Range (IQR), Skewness, and Kurtosis."""
"""
print("mean:",df["price"].mean())
print("median:",df["price"].median())
print("mode:",df["price"].mode()[0])
"""


""""c) Compute the following measures of variability for the ‘price’ column – Range, Inter-Quartile Range (IQR), Skewness, and Kurtosis.""" 
"""
print("Range:", df['price'].max() - df['price'].min())
print("IQR:", df['price'].quantile(0.75) - df['price'].quantile(0.25))
print("Skewness:", df['price'].skew())
print("Kurtosis:", df['price'].kurt())
"""
    
    
"""d) Create a Histogram (20 bins) for the ‘price’ column with proper title, labels, and grid."""
"""
df['price'].plot(kind='hist', bins=20, grid=True)
plt.title("Price Distribution")
plt.xlabel("Price")
plt.show()
"""



""""Create a KDE plot for the ‘price’ column. Add vertical lines for mean and median, and interpret the skewness and kurtosis based on the visualization and calculated values."""
"""
sns.kdeplot(df['price'], shade=True)
plt.axvline(df['price'].mean(), color='red', linestyle='--', label='Mean')
plt.axvline(df['price'].median(), color='blue', linestyle='--', label='Median')
plt.legend()
plt.title("KDE Plot of Price")
plt.show()
"""

""" 5h q"""
"""
python
import pandas as pd
from scipy import stats

df = pd.read_csv("titanic.csv")

# a) One-Sample t-test (Age vs 30)
t_stat, p_val = stats.ttest_1samp(df['Age'].dropna(), 30)
print("t-stat:", t_stat, "p-value:", p_val)

# b) Independent Samples t-test (Fare by Sex)
male_fare = df[df['Sex']=='male']['Fare']
female_fare = df[df['Sex']=='female']['Fare']
levene_stat, levene_p = stats.levene(male_fare, female_fare)
t_stat, p_val = stats.ttest_ind(male_fare, female_fare, equal_var=(levene_p>0.05))
print("Levene’s test p-value:", levene_p)
print("t-stat:", t_stat, "p-value:", p_val)

# c) Paired Sample t-test (Fare vs Fare_after)
df['Fare_after'] = df['Fare'] * 1.1
t_stat, p_val = stats.ttest_rel(df['Fare'], df['Fare_after'])
print("Paired t-test:", t_stat, "p-value:", p_val)

# d) One-Way ANOVA (Fare across Pclass)
groups = [df[df['Pclass']==i]['Fare'] for i in df['Pclass'].unique()]
f_stat, p_val = stats.f_oneway(*groups)
print("ANOVA:", f_stat, "p-value:", p_val)

# e) Chi-Square test (Sex vs Survived)
contingency = pd.crosstab(df['Sex'], df['Survived'])
chi2, p_val, dof, expected = stats.chi2_contingency(contingency)
print("Chi-Square:", chi2, "p-value:", p_val)

"""



