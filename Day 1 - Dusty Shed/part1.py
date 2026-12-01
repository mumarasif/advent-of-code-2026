
from collections import Counter

with open("input.txt", "r") as file:
    ids = [int(line.strip()) for line in file if line.strip()]

frequency = Counter(ids)

top_three = frequency.most_common(3)

result = 1
for id, count in top_three:
    print(f"ID: {id}, Frequency: {count}")
    result *= id

print("Answer:", result)
