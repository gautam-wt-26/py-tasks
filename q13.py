import threading

def search_chunk(lines, pattern, results, index):
    count = 0
    for line in lines:
        if pattern in line:
            count += 1
    results[index] = count


def threaded_search(file_path, pattern, num_threads=4):
    with open(file_path, "r") as f:
        lines = f.readlines()

    chunk_size = len(lines) // num_threads
    threads = []
    results = [0] * num_threads

    for i in range(num_threads):
        start = i * chunk_size
        end = None if i == num_threads - 1 else (i + 1) * chunk_size

        t = threading.Thread(
            target=search_chunk,
            args=(lines[start:end], pattern, results, i)
        )
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    return sum(results)