import numpy as np
import pandas as pd

import csv

insta_list=list()
study_list=list()
with open("digital_behaviour.csv","r",encoding="utf-8") as f:
    reader=csv.DictReader(f)
    for row in reader:
        insta_list.append(int(row["Instagram_Minutes"]))
        study_list.append(int(row["Study_Minutes"]))
    
insta_list=insta_list[:7]
study_list=study_list[:7]

insta_array=np.array(insta_list)
study_array=np.array(study_list)

print(insta_array)
print(study_array)

sum=np.sum(insta_array)
print("sum:",sum)

avg=np.mean(insta_array)
print(insta_array)
print(avg)
print(np.size(insta_array))

print(insta_array[-1])
print(insta_array[0])

print(insta_array[1:4])
print(insta_array[:3])
print(insta_array/60)