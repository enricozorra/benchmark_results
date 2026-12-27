from typing import List, Dict

def filter_contained_bboxes(bboxes: List[Dict[str, int]]) -> List[Dict[str, int]]:
    contained_indices = set()
    
    for i in range(len(bboxes)):
        for j in range(i + 1, len(bboxes)):
            box1 = bboxes[i]
            box2 = bboxes[j]
            
            if (box1['column_min'] >= box2['column_min'] and
                box1['row_min'] >= box2['row_min'] and
                box1['column_max'] <= box2['column_max'] and
                box1['row_max'] <= box2['row_max']):
                
                contained_indices.add(i)
                contained_indices.add(j)
    
    return [bbox for i, bbox in enumerate(bboxes) if i not in contained_indices]