import pandas as pd
import numpy as np

#data = {
#    "Name": ["Ash","Peter","Tina"],    
#    "Age": [10,12,13],
#    "IQ": [0.1, 0.2, 0.3],
#    "Friends": [5,6,7],
#}
data = {
    "Mon": [10,12,13],
    "Tue": [0.1, 0.2, 0.3],
    "Wed": [5,6,7],
}

df = pd.DataFrame(data, index=["Coffee","Tea","Water"])
print(df)
#df *= 3
#print(df)
#print(df.loc[:,"Age":"Friends"])
#df = np.sin(df.loc[:,"Age":"Friends"])
#print(df)

df.loc["Coffee":"Tea"] -=100
print(df)

