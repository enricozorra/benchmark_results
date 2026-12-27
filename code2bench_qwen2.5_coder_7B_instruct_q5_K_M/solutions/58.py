from typing import List

def insert_lines_into_block(block_bbox: List[float], line_height: float, page_w: float, page_h: float) -> List[List[float]]:
    x0, y0, x1, y1 = block_bbox
    block_height = y1 - y0
    block_width = x1 - x0

    if block_height < 2 * line_height:
        return [[x0, y0, x1, y0 + line_height]]

    if block_height > 0.25 * page_h and 0.25 * page_w <= block_width <= 0.5 * page_w:
        num_lines = int(block_height / line_height)
        lines = []
        for i in range(num_lines):
            lines.append([x0, y0 + i * line_height, x1, y0 + (i + 1) * line_height])
        return lines

    if block_width > 0.4 * page_w:
        return [[x0, y0, x1, y0 + line_height], [x0, y0 + line_height, x1, y0 + 2 * line_height], [x0, y0 + 2 * line_height, x1, y0 + 3 * line_height]]

    if 0.25 * page_w <= block_width < 0.4 * page_w:
        num_lines = int(block_height / line_height)
        lines = []
        for i in range(num_lines):
            lines.append([x0, y0 + i * line_height, x1, y0 + (i + 1) * line_height])
        return lines

    if block_width < 0.25 * page_w and block_height / block_width > 1.2:
        return [[x0, y0, x1, y0 + line_height]]

    return [[x0, y0, x1, y0 + line_height], [x0, y0 + line_height, x1, y0 + 2 * line_height]]