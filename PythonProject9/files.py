import csv
file=open(r'C:\Users\FUTURA 11\OneDrive\Desktop\marks.csv','r')
content=csv.DictReader(file)
for i in content:
    print(i['name'])
file.close()
