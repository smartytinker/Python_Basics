import heapq

hospital = []

heapq.heappush(hospital, (1, "Heart Attack"))
heapq.heappush(hospital, (2, "Bone Fracture"))
heapq.heappush(hospital, (3, "Broken Finger"))

print(hospital)

heapq.heappop(hospital)
print(hospital)
heapq.heappop(hospital)
print(hospital)
heapq.heappop(hospital)
print(hospital)