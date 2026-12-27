from typing import List

def get_minimum_num_micro_batch_size(total_lengths: List[int], max_tokens_per_gpu: int) -> int:
    num_batches = 0
    current_batch_length = 0
    
    for length in total_lengths:
        if current_batch_length + length <= max_tokens_per_gpu:
            current_batch_length += length
        else:
            num_batches += 1
            current_batch_length = length
    
    return num_batches + (current_batch_length > 0)