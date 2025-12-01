import os
import random
import sys
from pathlib import Path

SMALL_DATASET_SIZE = 900 * 1024
MEDIUM_DATASET_SIZE = 300 * 1024 * 1024
LARGE_DATASET_SIZE = 2 * 1024 * 1024 * 1024

def create_dir(path, partitions):
    curr = path 
    i = 0
    for dir_size in partitions:
        dir_path = os.path.join(curr, f"dir{i}")
        os.mkdir(dir_path)
        
        curr = create_txt(dir_path, dir_size)
        i += 1

def create_txt(path, size):
    partitions = []
    
    if size <= 1:
        partitions.append(size)
    else:
        num_partition = random.randint(3, 10)  
        while size > 0 and num_partition > 1:
            max_partition_size = max(1, size // 2)
            partition_size = random.randint(1, max_partition_size)
            partitions.append(partition_size)
            size -= partition_size
            num_partition -= 1

        partitions.append(size)

    random.shuffle(partitions)

    total_size = sum(partitions)
    if total_size != sum(partitions):
        print(f"Error: partition sizes do not sum to {sum(partitions)}")
        sys.exit()

    for j, partition_size in enumerate(partitions):
        filepath = os.path.join(path, f"test{j}.txt") 
        with open(filepath, "w") as f:
            f.write("a" * partition_size)
    
    return path  

# n, b = input("Enter the size (xx bytes/ xx KB/ xx MB/ xx GB): ").strip().split()
# if (b == "bytes"):
#     n = int(n)
# elif (b.upper() == "KB"):
#     n = int(n) * 1024
# elif (b.upper() == "MB"):
#     n = int(n) * 1024 * 1024
# elif (b.upper() == "GB"):
#     n = int(n) * 1024 * 1024 * 1024
# else:
#     print("Enter in proper format")
#     sys.exit()

# print("n", n)

small_dataset_path = Path('./bench_data/small_dataset')
medium_dataset_path = Path('./bench_data/medium_dataset')
large_dataset_path = Path('./bench_data/large_dataset')
os.makedirs(small_dataset_path)
os.mkdir(medium_dataset_path)
os.mkdir(large_dataset_path)

# path = Path(input("Enter path: "))

def get_random_partitions(n: int):
    num_partition = random.randint(10, 20)  
    partitions = []

    if n <= 1:
        partitions.append(n)
    else:
        for _ in range(num_partition - 1):
            max_partition_size = max(1, n // 2)  
            partition_size = random.randint(1, max_partition_size)
            partitions.append(partition_size)
            n -= partition_size

        if n > 0:
            partitions.append(n)
        else:
            partitions.append(1)

    random.shuffle(partitions)
    return partitions

if __name__=='__main__':

    print(SMALL_DATASET_SIZE)
    print(MEDIUM_DATASET_SIZE)
    print(LARGE_DATASET_SIZE)
    small_partitions = get_random_partitions(SMALL_DATASET_SIZE)
    create_dir(small_dataset_path, small_partitions)

    medium_partitions = get_random_partitions(MEDIUM_DATASET_SIZE)
    create_dir(medium_dataset_path, medium_partitions)

    large_partitions = get_random_partitions(LARGE_DATASET_SIZE)
    create_dir(large_dataset_path, large_partitions)
