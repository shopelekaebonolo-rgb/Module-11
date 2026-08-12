import statistics


marks = [45,67,33, 49,73,13]

mean_mark = statistics.mean(marks) 
median_mark = statistics.median(marks) 

print(marks)

from collections import Counter
# use the existing 'marks' list and count occurrences
markscount = Counter(marks)
print(markscount)

