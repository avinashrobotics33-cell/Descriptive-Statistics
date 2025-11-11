Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> import numpy as np
>>> import pandas as pd
>>> import seaborn as sns
>>> import matplotlib.pyplot as plt
>>> Data=pd.read_csv(r"C:\Users\Lenovo\Desktop\Pyhton_Practice\04-03-2022\Descriptive_Statistics.csv")
>>> Data
    Mthly_HH_Income  ...  No_of_Earning_Members
0              5000  ...                      1
1              6000  ...                      1
2             10000  ...                      1
3             10000  ...                      1
4             12500  ...                      1
5             14000  ...                      1
6             15000  ...                      1
7             18000  ...                      1
8             19000  ...                      1
9             20000  ...                      2
10            20000  ...                      2
11            22000  ...                      1
12            23400  ...                      1
13            24000  ...                      2
14            24000  ...                      2
15            25000  ...                      1
16            25000  ...                      1
17            25000  ...                      3
18            29000  ...                      1
19            30000  ...                      1
20            30500  ...                      1
21            32000  ...                      1
22            34000  ...                      1
23            34000  ...                      1
24            35000  ...                      1
25            35000  ...                      2
26            39000  ...                      1
27            40000  ...                      1
28            42000  ...                      1
29            43000  ...                      1
30            45000  ...                      3
31            45000  ...                      2
32            45000  ...                      1
33            45000  ...                      1
34            46000  ...                      1
35            47000  ...                      4
36            50000  ...                      1
37            50500  ...                      2
38            55000  ...                      2
39            60000  ...                      1
40            60000  ...                      1
41            65000  ...                      2
42            70000  ...                      1
43            80000  ...                      1
44            85000  ...                      2
45            90000  ...                      3
46            98000  ...                      2
47           100000  ...                      3
48           100000  ...                      2
49           100000  ...                      1

[50 rows x 7 columns]
Data.head()
   Mthly_HH_Income  ...  No_of_Earning_Members
0             5000  ...                      1
1             6000  ...                      1
2            10000  ...                      1
3            10000  ...                      1
4            12500  ...                      1

[5 rows x 7 columns]
Data.info()
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 50 entries, 0 to 49
Data columns (total 7 columns):
 #   Column                    Non-Null Count  Dtype 
---  ------                    --------------  ----- 
 0   Mthly_HH_Income           50 non-null     int64 
 1   Mthly_HH_Expense          50 non-null     int64 
 2   No_of_Fly_Members         50 non-null     int64 
 3   Emi_or_Rent_Amt           50 non-null     int64 
 4   Annual_HH_Income          50 non-null     int64 
 5   Highest_Qualified_Member  50 non-null     object
 6   No_of_Earning_Members     50 non-null     int64 
dtypes: int64(6), object(1)
memory usage: 2.9+ KB
Data.shape
(50, 7)
Data.describe()
       Mthly_HH_Income  ...  No_of_Earning_Members
count        50.000000  ...              50.000000
mean      41558.000000  ...               1.460000
std       26097.908979  ...               0.734291
min        5000.000000  ...               1.000000
25%       23550.000000  ...               1.000000
50%       35000.000000  ...               1.000000
75%       50375.000000  ...               2.000000
max      100000.000000  ...               4.000000

[8 rows x 6 columns]
Data.isna().any()
Mthly_HH_Income             False
Mthly_HH_Expense            False
No_of_Fly_Members           False
Emi_or_Rent_Amt             False
Annual_HH_Income            False
Highest_Qualified_Member    False
No_of_Earning_Members       False
dtype: bool

Data["Mthly_HH_Expense"].mean()
np.float64(18818.0)

Data["Mthly_HH_Expense"].median()
np.float64(15500.0)

mth_exp_tmp=pd.crosstab(index=Data["Mthly_HH_Expense"], columns="count")
     
mth_exp_tmp.reset_index(inplace=True)
     
mth_exp_tmp[mth_exp_tmp['count']==Data.Mthly_HH_Expense.value_counts().max()]
     
col_0  Mthly_HH_Expense  count
18                25000      8
Data["Highest_Qualified_Member"].value_counts().plot(kind="bar")
     
<Axes: xlabel='Highest_Qualified_Member'>
plt.show()
     
Data.plot(x="Mthly_HH_Income", y="Mthly_HH_Expense")
     
<Axes: xlabel='Mthly_HH_Income'>
IQR=Data["Mthly_HH_Expense"].quantile(0.75)-Data["Mthly_HH_Expense"].quantile(0.25)
     
plt.show()
     
pd.DataFrame(Data.iloc[:,0:5].std().to_frame()).T
     
   Mthly_HH_Income  Mthly_HH_Expense  ...  Emi_or_Rent_Amt  Annual_HH_Income
0     26097.908979      12090.216824  ...      6241.434948     320135.792123

[1 rows x 5 columns]
pd.DataFrame(Data.iloc[:,0:4].var().to_frame()).T
     
   Mthly_HH_Income  Mthly_HH_Expense  No_of_Fly_Members  Emi_or_Rent_Amt
0     6.811009e+08      1.461733e+08           2.302449     3.895551e+07

Data["Highest_Qualified_Member"].value_counts().to_frame().T
     
Highest_Qualified_Member  Graduate  Under-Graduate  ...  Post-Graduate  Illiterate
count                           19              10  ...              6           5

[1 rows x 5 columns]
Data["Highest_Qualified_Member"].value_counts().to_frame().T
     
Highest_Qualified_Member  Graduate  Under-Graduate  ...  Post-Graduate  Illiterate
count                           19              10  ...              6           5

[1 rows x 5 columns]

Data["No_of_Earning_Members"].value_counts().plot(kind="bar")
     
<Axes: xlabel='No_of_Earning_Members'>
plt.show()
     
Coeff_of_var_StockA=10/15
     
print(Coeff_of_var_StockA)
     
0.6666666666666666
Coeff_of_var_StockB=5/10
     
print(Coeff_of_var_StockB)
     
0.5
