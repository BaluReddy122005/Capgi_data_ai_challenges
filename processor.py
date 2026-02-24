import os
from multiprocessing import Pool, cpu_count
from utils import read_file_generator


# Simulate processing

def process_file(filepath):

    count = 0

    for line in read_file_generator(filepath):

        count += 1

    return count


# ========================
# Baseline
# ========================

def baseline_process(folder):

    total = 0

    files = os.listdir(folder)

    for file in files:

        path = os.path.join(folder, file)

        total += process_file(path)

    return len(files)


# ========================
# Multiprocessing
# ========================

def optimized_process(folder):

    files = os.listdir(folder)

    paths = [os.path.join(folder, f) for f in files]

    with Pool(cpu_count()) as pool:

        pool.map(process_file, paths)

    return len(files)