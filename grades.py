top_performers = {"HD": 10, "D": 13}
remaining = {"C": 23, "P": 40, "F": 9}

print(f"There are {top_performers["HD"]} HD students and {top_performers["D"]} D students")
print(f"There are {remaining['C']} C students, {remaining['P']} P students and {remaining['F']} F students")

num_top = 0
for t in top_performers.values():
    num_top += t

remaining_total = 0
for r in remaining.values():
    remaining_total += r


print(f"top performer has {num_top} students, remaining students have {remaining_total} students")

combined = {}
for key in top_performers:
    combined[key] = top_performers[key]

for key in remaining:
    combined[key] = remaining[key]
        
print(combined)


combined["HD"] = 7
combined["D"] = 16
print(combined)