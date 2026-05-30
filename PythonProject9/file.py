import csv

details=[
    ['Name','Mark','Rollno'],
    ['Anu',85,10],
    ['Sonu',95,12],
]

with open(r'C:\Users\FUTURA 11\OneDrive\Desktop\marks.csv','w',newline='') as file:
    data = csv.writer(file)
    data.writerows(details)