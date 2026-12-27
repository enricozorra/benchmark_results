from typing import List, Dict

def filter_contained_bboxes(bboxes: List[Dict[str, int]]) -> List[Dict[str, int]]:
    to_remove = set()
    for i in range(len(bboxes)):
        for j in range(i + 1, len(bboxes)):
            bbox_i = bboxes[i]
            bbox_j = bboxes[j]
            if (bbox_i['column_min'] >= bbox_j['column_min'] and
                bbox_i['row_min'] >= bbox_j['row_min'] and
                bbox_i['column_max'] <= bbox_j['column_max'] and
                bbox_i['row_max'] <= bbox_j['row_max']):
                to_remove.add(i)
            elif (bbox_j['column_min'] >= bbox_i['column_min'] and
                  bbox_j['row_min'] >= bbox_i['row_min'] and
                  bbox_j['column_max'] <= bbox_i['column_max'] and
                  bbox_j['row_max'] <= bbox_i['row_max']):
                to_remove.add(j)
    return [bboxes[i] for i in range(len(bboxes)) if i not in to_remove]