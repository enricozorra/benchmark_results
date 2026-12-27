from typing import List

def greedy_partition(seqlen_list: List[int], k_partitions: int, equal_size: bool) -> List[List[int]]:
    if equal_size and len(seqlen_list) % k_partitions != 0:
        raise AssertionError("Equal-sized partitions are not possible when the number of sequence lengths is not divisible by the number of partitions.")
    
    # Sort the list in descending order to prioritize larger sequences
    seqlen_list.sort(reverse=True)
    
    # Initialize the result list with empty lists
    partitions = [[] for _ in range(k_partitions)]
    
    # Assign sequence lengths to each partition
    for i, seq_len in enumerate(seqlen_list):
        partitions[i % k_partitions].append(seq_len)
    
    return partitions