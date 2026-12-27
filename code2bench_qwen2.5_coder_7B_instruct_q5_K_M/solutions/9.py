from typing import List

def greedy_partition(seqlen_list: List[int], k_partitions: int, equal_size: bool) -> List[List[int]]:
    if equal_size and len(seqlen_list) % k_partitions != 0:
        raise AssertionError("Cannot create equal-sized partitions")

    # Initialize partitions with empty lists
    partitions = [[] for _ in range(k_partitions)]
    partition_sums = [0] * k_partitions

    for i, length in enumerate(seqlen_list):
        # Find the partition with the smallest sum
        min_sum_index = partition_sums.index(min(partition_sums))
        partitions[min_sum_index].append(i)
        partition_sums[min_sum_index] += length

    return partitions