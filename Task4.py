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
TASK 4:
The telephone company want to identify numbers that might be doing
telephone marketing. Create a set of possible telemarketers:
these are numbers that make outgoing calls but never send texts,
receive texts or receive incoming calls.

Print a message:
"These numbers could be telemarketers: "
<list of numbers>
The list of numbers should be print out one per line in lexicographic order with no duplicates.
"""
non_telemarketers = set()

for row in texts:
    if row and len(row) >= 2:
        non_telemarketers.add(row[0])
        non_telemarketers.add(row[1])

for row in calls:
    if row and len(row) >= 2:
        # row[1] is the receiver of the call (incoming)
        non_telemarketers.add(row[1])

# Numbers that make outgoing calls
outgoing_callers = set()
for row in calls:
    if row:
        outgoing_callers.add(row[0])

# Telemarketers are outgoing_callers MINUS non_telemarketers
potential_telemarketers = []
for number in outgoing_callers:
    if number not in non_telemarketers:
        potential_telemarketers.append(number)

# Sort and print the results
telemarketer_list = sorted(potential_telemarketers)

print("These numbers could be telemarketers: ")
for number in telemarketer_list:
    print(number)
