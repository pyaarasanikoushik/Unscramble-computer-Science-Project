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
TASK 3:
(080) is the area code for fixed line telephones in Bangalore.
Fixed line numbers include parentheses, so Bangalore numbers
have the form (080)xxxxxxx.)

Part A: Find all of the area codes and mobile prefixes called by people
in Bangalore. In other words, the calls were initiated by "(080)" area code
to the following area codes and mobile prefixes:
 - Fixed lines start with an area code enclosed in brackets. The area
   codes vary in length but always begin with 0.
 - Mobile numbers have no parentheses, but have a space in the middle
   of the number to help readability. The prefix of a mobile number
   is its first four digits, and they always start with 7, 8 or 9.
 - Telemarketers' numbers have no parentheses or space, but they start
   with the area code 140.

Print the answer as part of a message:
"The numbers called by people in Bangalore have codes:"
 <list of codes>
The list of codes should be print out one per line in lexicographic order with no duplicates.

Part B: What percentage of calls from fixed lines in Bangalore are made
to fixed lines also in Bangalore? In other words, of all the calls made
from a number starting with "(080)", what percentage of these calls
were made to a number also starting with "(080)"?

Print the answer as a part of a message::
"<percentage> percent of calls from fixed lines in Bangalore are calls
to other fixed lines in Bangalore."
The percentage should have 2 decimal digits
"""

bangalore_calls = []
for call in calls:
    if call and call[0].startswith('(080)'):
        bangalore_calls.append(call)

def get_code(number):
    if number and number[0] == '(':
        try:
            # Find the closing parenthesis
            end_index = 0
            for i in range(1, len(number)):
                if number[i] == ')':
                    end_index = i
                    break
            # Return the area code including parentheses
            if end_index > 0:
                return number[:end_index + 1]
        except:
            pass
    
    # Check for Telemarketers: start with 140
    if number and number.startswith('140'):
        return '140'

    # Check for Mobile numbers: first four digits, starts with 7, 8, or 9
    if number:
        cleaned_number = ''
        for char in number:
            if char != ' ':
                cleaned_number = cleaned_number + char

        if len(cleaned_number) >= 4:
            first_digit = cleaned_number[0]
            if first_digit == '7' or first_digit == '8' or first_digit == '9':
                return cleaned_number[:4]

    return None

called_codes = set()
for call in bangalore_calls:
    code = get_code(call[1])
    if code is not None:
        called_codes.add(code)        

sorted_codes = sorted(list(called_codes))
print("The numbers called by people in Bangalore have codes:")
for code in sorted_codes:
    print(code)

#part B
total_bangalore_calls = len(bangalore_calls)

count_bgl_to_bgl = 0
for call in bangalore_calls:
    if call[1].startswith('(080)'):
        count_bgl_to_bgl = count_bgl_to_bgl + 1

if total_bangalore_calls > 0:
    percentage = (count_bgl_to_bgl / total_bangalore_calls) * 100
else:
    percentage = 0.0    

formatted_percentage = "{:.2f}".format(percentage)

print(f"\n{formatted_percentage} percent of calls from fixed lines in Bangalore are calls")
print(f"to other fixed lines in Bangalore.")