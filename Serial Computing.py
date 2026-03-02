import time

start = time.time()

total = 0
for i in range(1, 1000001):
    total += i * i

end = time.time()

print("Total:", total)
print("Waktu eksekusi:", end - start)