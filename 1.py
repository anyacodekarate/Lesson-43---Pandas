import pandas as pd
import numpy as np

studentdata={"name":["Anya","Aayushi","Maahi","Kavya"],"age":[12,13,np.nan,30,],"From":["Pune","Jaipur","West Bengal","Pune"],"live in":["pune","pune","westbengal","jaipur"]}
indexlist=["a","b","c","d"]

myvar=pd.DataFrame(studentdata,index=indexlist)

print(myvar.info())
print(myvar.head())