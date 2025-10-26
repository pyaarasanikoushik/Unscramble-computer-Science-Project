"""
Read file into texts and calls.
It's ok if you don't understand how to read files.
"""
import csv
with open('texts.csv', 'r') as f:
    reader = csv.reader(f)
    texts = list(reader)

with open('calls.csv', 'r') as f:
    reader = csv.reader(f)
    calls = list(reader)


"""
TASK 1:
How many different telephone numbers are there in the records? 
Print a message:
"There are <count> different telephone numbers in the records."
"""
#the numbers migth appear in both texts and calls so we will use a set to store unique numbers coz we dont know if the numbers in the list will repeat or not 
count = set()

for record in texts:
    count.add(record[0])
    count.add(record[1])   

for record in calls:
    count.add(record[0])
    count.add(record[1])

print("There are", len(count), "different telephone numbers in the records.")