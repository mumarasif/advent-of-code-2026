
from collections import Counter

with open("input.txt", "r") as file:
    ids = [int(line.strip()) for line in file if line.strip()]

frequency = Counter(ids)

least_common = sorted(frequency.items(), key=lambda x: x[1])[:3]

result = 1

for id, count in least_common:
    print(f"ID: {id}, Frequency: {count}")
    result *= id

print("Answer:", result)
