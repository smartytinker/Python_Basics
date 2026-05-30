dic = {}
dic["siddhant@gmail.com"] = "sid kad"
dic["ravi@gmail.com"] = "ravi bhaskar"
dic["priya@gmail.com"] = "priya bapat"

print(dic)
print(dic["siddhant@gmail.com"])        # This happens in O(1)
print("siddhant@gmail.com" in dic)      # Only checks for keys

dic["priya@gmail.com"] = "priya sharma" # We can even edit here
print(dic)

del dic["siddhant@gmail.com"]           # You can even delete pairs
print(dic)

print(dic.values())
print(dic.keys())
print(dic.items())