import multiprocessing
import time

def hitung(start, end):
    total = 0
    for i in range(start, end):
        total += i * i
    return total

if __name__ == "__main__":
    start_time = time.time()

    pool = multiprocessing.Pool(processes=4)

    hasil = pool.starmap(hitung, [
        (1, 250000),
        (250000, 500000),
        (500000, 750000),
        (750000, 1000000)
    ])

    total = sum(hasil)

    end_time = time.time()

    print("Total:", total)
    print("Waktu eksekusi:", end_time - start_time)