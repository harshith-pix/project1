import csv

APP="Instagram"
minutes=list()
with open ("digital_behaviour.csv","r",encoding="utf-8") as file:
    reader=csv.DictReader(file)
    for row in reader:
        minutes.append(int(row["Instagram_Minutes"]))
minutes=minutes[:7]
# print(minutes)

total=sum(minutes)
avg=total/len(minutes)

# print("total",total)
# print("avg:",avg)

count=0
for mins in minutes:
    if mins>avg:
        count+=1
# print(count)

print(f"Minutes: {minutes}\nTotal:{total}\nAverage:{avg}")