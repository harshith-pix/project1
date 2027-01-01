import csv
import numpy as np

instagram_list=[]
study_list=[]

with open("digital_behaviour.csv","r",encoding="utf-8") as file:
    reader=csv.DictReader(file)
    for row in reader:
        instagram_list.append(int(row["Instagram_Minutes"]))
        study_list.append(int(row["Study_Minutes"]))

instagram_list=instagram_list[:7]
study_list=study_list[:7]

instagram=np.array(instagram_list)
study=np.array(study_list)

print("instagram",instagram)
print("study",study)

total=instagram.sum()
avg=instagram.mean()
high=instagram.max()
low=instagram.min()
days=len(instagram)

print("sum:",total)
print('avg',avg)
print("max",high)
print("min",low)
print("Days",days)

print('first day',instagram[0])
print('lastday',instagram[-1])
print('2nd day',instagram[1])

print('first 3',instagram[:3])

hours=instagram/60
print('hours per day',hours.round(2))

diff=study-instagram
print("study - differences",diff)

gate=instagram>100
print("the gate (t/f)",gate)

heavydays=instagram[instagram>100]
print("values that passed:",heavydays)

howmany=(instagram>100).sum()
print("how many passed:",howmany)

above_avg=instagram[instagram>avg]
print("above avg",above_avg)

mixed=np.array(["2026-09-01","Instagram",95])
print("mixed array",mixed)
print("data type",mixed.dtype)
# print(instagram)