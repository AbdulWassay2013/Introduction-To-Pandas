import pandas as pd
import numpy as np
exam_data = {"Name":["Abdul","Wassay","Ayyan","Hanan","Anas","Rayyan","Saad","Shayan","Ahmad","Ali"],"Score":[49,45,40,35,30,np.nan,29,np.nan,25,15],"Attempts":[1,2,3,2,3,1,2,3,1,2],"Qualify":["Yes","Yes","Yes","Yes","Yes","No","No","No","No","No"]}
labels = ["Student 1","Student 2","Student 3","Student 4","Student 5","Student 6","Student 7","Student 8","Student 9","Student 10"]
df = pd.DataFrame(exam_data,index = labels)
print(df)
print("Summary of The Basic Information")
print(df.info())
print("Printing The First Five Rows")
print(df.head(3))
print("Printing The last Five Rows")
print(df.tail(4))
