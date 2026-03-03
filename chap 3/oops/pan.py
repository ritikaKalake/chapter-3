'''Pandas Tutorial
Pandas is a Python library.
Pandas is used to analyze data.
What is Pandas?                 
Pandas is a Python library used for working with data sets.
It has functions for analyzing,restructuring, cleaning, merging and manipulating data.
The name "Pandas" has a reference to both "Panel Data", and "Python Data
Analysis"
and was created by Wes McKinney in 2008.


Why Use Pandas?
Pandas allows us to analyze big data and make conclusions based on statistical theories.
Pandas can clean messy data sets, and make them readable and relevant.
Relevant data is very important in data science.
Data Science: is a branch of computer science where we study how to store,
    use and analyze
    data for deriving information from it.
Pandas as pd
Pandas is usually imported under the pd alias.

alias: In Python alias are an alternate name for referring to the same thing.
Create an alias with the as keyword while importing:

import pandas as pd
Now the Pandas package can be referred to as pd instead of pandas.

#Pandas Series
What is a Series?
A Pandas Series is like a column in a table.

It is a one-dimensional array that is capable of
storing various data types.The row labels of series are called the
index.We can easily convert the list, tuple and dictionary into
series using "series" method.
Data: It can be any list, dictionary or scalar value.
#Create a simple Pandas Series from a list:

import pandas as pd
a = [1, 7, 2]
myvar = pd.Series(a)
print(myvar)

#Labels

If nothing else is specified, the values are labeled with
their index number. First value has index 0,
second value has index 1 etc.

This label can be used to access a specified value.

import pandas as pd

a = [1, 7, 2]
myvar = pd.Series(a)
print(myvar[1])


Create Labels
With the index argument, you can name your own labels.

import pandas as pd
a = [1, 7, 2]
myvar = pd.Series(a, index = ["x", "y", "z"])
print(myvar)

import pandas as pd

a = [1, 7, 2]
myvar = pd.Series(a, index = ["x", "y", "z"])
print(myvar["y"])


Key/Value Objects as Series
You can also use a key/value object, like a dictionary, when creating a Series.

Example
Create a simple Pandas Series from a dictionary:

import pandas as pd

calories = {"day1": 420, "day2": 380, "day3": 390}

myvar = pd.Series(calories)

print(myvar)

#The keys of the dictionary become the labels.
#Create a Series using only data from "day1" and "day2":

import pandas as pd

calories = {"day1": 420, "day2": 380, "day3": 390}

myvar = pd.Series(calories, index = ["day1", "day2"])

print(myvar)

#Pandas DataFrames
DataFrames
Data sets in Pandas are usually multi-dimensional tables,or
two-dimensional array with labeled axes(rows and columns)
called DataFrames.
It is widely used data structure of pandas.

Series is like a column, a DataFrame is the whole table.
It is denoted as "columns" in case of columns and "index" in case
of rows.
#create dataframe using list:

import pandas as pd
x=['python','pandas']

df=pd.DataFrame(x)
print(df)


#create series from dict

import pandas as pd

mydataset = {
  'cars': ["BMW", "Volvo", "Ford"],
  'passings': [3, 7, 3]
}

myvar = pd.DataFrame(mydataset)
print(myvar)


#Create a DataFrame from two Series:



import pandas as pd

data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}

myvar = pd.DataFrame(data)

print(myvar)


Locate Row
As you can see from the result above, the DataFrame is like a table
with rows and columns.

Pandas use the loc attribute to return one or more specified row(s)

import pandas as pd
data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}

#load data into a DataFrame object:
df = pd.DataFrame(data)

print(df.loc[2])
'''
#Return row 0 and 1:
'''
import pandas as pd
data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}

#load data into a DataFrame object:
df = pd.DataFrame(data)

print(df.loc[[0, 2]])
'''
#Named Indexes
#With the index argument, you can name your own indexes.
'''
import pandas as pd

data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}

df = pd.DataFrame(data, index = ["day1", "day2", "day3"])

print(df)

Locate Named Indexes
Use the named index in the loc attribute to return the specified row(s).

import pandas as pd

data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}

df = pd.DataFrame(data, index = ["day1", "day2", "day3"])

print(df.loc["day2"])

Reindex:
    Reindex is to confirm dataframe to a new index with optional filling
    logic and to place Na/Nan in that location where the values are not
    present in the previous index.
    reindexing is used to change the index of the rows and columns
    of the dataframe.
    Default value in the new index are assigned NaN if it is not present
    in the dataframe.
# handle missing values
# import the pandas library


import pandas as pd
import numpy as np

df = pd.DataFrame(np.random.randn(5, 3), index=['a', 'c', 'e', 'f',
'h'],columns=['one', 'two', 'three'])

df = df.reindex(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'])

print (df)


To make detecting missing values easier (and across different array dtypes),
Pandas provides the isnull() and notnull() functions,
which are also methods on Series and DataFrame objects −

import pandas as pd
import numpy as np

df = pd.DataFrame(np.random.randn(5, 3), index=['a', 'c', 'e', 'f',
'h'],columns=['one', 'two', 'three'])

df = df.reindex(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'])

print (df['one'].isnull())

import pandas as pd
import numpy as np

df = pd.DataFrame(np.random.randn(5, 3), index=['a', 'c', 'e', 'f',
'h'],columns=['one', 'two', 'three'])

df = df.reindex(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'])

print (df['one'].notnull())


Replace NaN with a Scalar Value
The following program shows how you can replace "NaN" with "0".


import pandas as pd
import numpy as np

df = pd.DataFrame(np.random.randn(3, 3), index=['a', 'c', 'e'],columns=['one',
'two', 'three'])

df = df.reindex(['a', 'b', 'c'])

print (df)
print ("NaN replaced with '0':")
print (df.fillna(0))




#Fill NA Forward and Backward
Using the concepts of filling discussed in
the ReIndexing Chapter we will fill the missing values.
Pad/fill:
    it is used to propagate the last valid observation forward to
    the next valid observation.
#pad/fill
#Fill methods Forward


import pandas as pd
import numpy as np

df = pd.DataFrame(np.random.randn(5, 3), index=['a', 'c', 'e', 'f',
'h'],columns=['one', 'two', 'three'])

df = df.reindex(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'])
print(df)
print("------------------------")
print (df.ffill())


backfill/bfill:
to fill the gap ,it uses the next valid observation.
#bfill/backfill
#Fill methods Backward



import pandas as pd
import numpy as np

df = pd.DataFrame(np.random.randn(5, 3), index=['a', 'c', 'e', 'f',
'h'],columns=['one', 'two', 'three'])

df = df.reindex(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'])

print (df.bfill())

#Drop Missing Values
import pandas as pd
import numpy as np

df = pd.DataFrame(np.random.randn(5, 3), index=['a', 'c', 'e', 'f',
'h'],columns=['one', 'two', 'three'])

df = df.reindex(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'])
print (df.dropna())
#Replace Missing (or) Generic Values
'''
import pandas as pd

df = pd.DataFrame({'one':[10,20,30,40,50,2000], 'two':[1000,0,30,40,50,60]})
print(df)
print (df.replace({1000:10,2000:60}))


