def clean(names):
    left = 0
    for right in range(len(names)):
        if names[left] != names[right]:
            left = left + 1
            names[left] = names[right]
    return left + 1

names = ["Aman", "Aman", "Bhavna", "Chirag", "Chirag", "Divya"]
count = clean(names)
print(names[:count])
