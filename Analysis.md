## Task 0

**description**
Determine the **first record** in the `texts.csv` file and the **last record** in the `calls.csv` file, printing all corresponding field values.

**approach**:
1. Read both `texts.csv` and `calls.csv` into lists.
2. Access the first record of texts using `texts[0]`.
3. Access the last record of calls using `calls[-1]`.
4. Extract and print the required fields (numbers, time, and duration for calls).

**complexity analysis**:
- **algorithm**: Direct List Indexing
- **big o notaion**: $O(1)$
- **justification**: Accessing elements at known positions (first and last) in an already loaded list takes a constant amount of time, $O(1)$, regardless of the data size.

***

## Task 1

**description**
Calculate the **total count of unique telephone numbers** present across both the `texts.csv` and `calls.csv` records.

**approach**:
1. Initialize an empty Python `set` (`count`) to automatically handle uniqueness.
2. Iterate through every record in `texts` and add the sender (`record[0]`) and receiver (`record[1]`) to the set.
3. Iterate through every record in `calls` and add the caller (`record[0]`) and receiver (`record[1]`) to the set.
4. The final length of the set gives the total count of unique numbers.

**complexity analysis**:
- **algorithm**: Set Aggregation
- **big o notaion**: $O(T + C)$
- **justification**: The process involves two linear passes: one through $T$ text records and one through $C$ call records. Adding an element to a Python set is, on average, an $O(1)$ operation. The total time complexity is linear, proportional to the total number of records ($T+C$).

***

## Task 2

**description**
Identify the telephone number that accumulated the **longest total duration** of time spent on the phone, considering both outgoing and incoming calls.

**approach**:
1. Initialize a dictionary (`timespent`) to map each number to its cumulative call duration.
2. Iterate through every record in the `calls` list.
3. For each call, add the duration (converted to an integer) to the cumulative time for **both** the calling number (`record[0]`) and the answering number (`record[1]`).
4. Find the key (telephone number) in the dictionary corresponding to the maximum value (total time).

**complexity analysis**:
- **algorithm**: Hash Map (Dictionary) Aggregation and Max Key Search
- **big o notaion**: $O(C)$
- **justification**: The primary operation is a single pass through the $C$ call records, where dictionary lookups and updates are $O(1)$ on average. Finding the maximum time at the end is also proportional to the number of unique numbers, which is at most $2C$.

***

## Task 3

**description**
Part A: Find all unique area codes and mobile prefixes called by numbers originating from Bangalore (`(080)`). Part B: Calculate the percentage of calls originating from `(080)` that also terminate at an `(080)` fixed line.

**approach**:
1. **Filter Calls:** Create a list containing only calls where the calling number starts with `(080)`.
2. **Code Extraction (Part A):** Define a function to extract the destination code from the receiver number:
    * Fixed lines: code enclosed in parentheses (e.g., `(080)`).
    * Telemarketers: `140`.
    * Mobile numbers: first four digits if they start with '7', '8', or '9'.
    * Collect these unique codes in a `set` and then `sort()` the resulting list.
3. **Percentage Calculation (Part B):** Divide the count of calls where **both** caller and receiver start with `(080)` by the total count of calls originating from `(080)`, then multiply by 100. Format the result to two decimal places.

**complexity analysis**:
- **algorithm**: Filtering, String Parsing, and Set Operations
- **big o notaion**: $O(C + U \log U)$
- **justification**: A single linear pass through the $C$ call records dominates the time complexity for filtering and code extraction ($O(C)$). $U$ is the number of unique codes. The final sorting operation adds $O(U \log U)$.

***

## Task 4

**description**
Identify potential telemarketers: numbers that make **outgoing calls** but **never** send texts, receive texts, or receive incoming calls.

**approach**:
1. **Identify Non-Telemarketers (NT):** Create a set (`non_telemarketers`) of all numbers that participated in communication other than being the sole caller:
    * Text Senders/Receivers (from `texts`).
    * Call Receivers (from `calls`).
2. **Identify Outgoing Callers (OC):** Create a set (`outgoing_callers`) of all numbers that appear in the caller field of `calls`.
3. **Find Telemarketers:** Iterate through the `outgoing_callers` set. Any number present in **OC** but **not** present in **NT** is a potential telemarketer.
4. **Sort:** Collect these potential telemarketers into a list and use the `sorted()` function.

**complexity analysis**:
- **algorithm**: Set Difference and Sorting
- **big o notaion**: $O(T + C + P \log P)$
- **justification**: Building the sets requires linear time based on the total number of records ($O(T+C)$) due to the $O(1)$ average time for set insertion. The final filtering and set difference operation is efficient, followed by sorting $P$ telemarketer numbers, which adds $O(P \log P)$.