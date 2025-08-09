import time
import multiprocessing as mp
from search_engine import generate_address_variants

def search_worker(start_key_int, step, target_address, direction, formats, found_event, worker_id=0):
    key_int = start_key_int
    count = 0
    start_time = time.time()
    report_interval = 5  # seconds
    last_report = time.time()

    while not found_event.is_set():
        priv_key_hex = hex(key_int)[2:].zfill(64)
        variants = generate_address_variants(priv_key_hex, formats)

        for fmt, addr in variants:
            if addr == target_address:
                with open("found.txt", "w") as f:
                    f.write(f"Match found!\nPrivate Key (HEX): {priv_key_hex}\nAddress: {addr} ({fmt})\n")
                found_event.set()
                print(f"✅ [Worker {worker_id}] Match found! Saved to found.txt")
                return

        key_int = key_int + step if direction == "forward" else key_int - step
        count += 1

        now = time.time()
        if now - last_report >= report_interval:
            elapsed = now - start_time
            kps = count / elapsed if elapsed > 0 else 0
            print(f"[Worker {worker_id}] Checked: {count:,} keys | Speed: {kps:,.0f} keys/sec")
            last_report = now

def start_search(target_address, start_priv_key_hex, method, formats, num_processes=4):
    direction = "forward" if method == "sequential" else "reverse"
    start_key_int = int(start_priv_key_hex, 16)
    step = 1

    found_event = mp.Event()
    workers = []
    for i in range(num_processes):
        worker_start = start_key_int + i * step if direction == "forward" else start_key_int - i * step
        p = mp.Process(target=search_worker, args=(
            worker_start, step * num_processes, target_address, direction, formats, found_event, i
        ))
        workers.append(p)
        p.start()

    for p in workers:
        p.join()
