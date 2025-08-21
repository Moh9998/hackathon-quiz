from typing import List, Dict, Optional

def find_missing_ranges(frames: List[int]) -> Dict[str, object]:
    if not frames:
        return {"gaps": [], "longest_gap": None, "missing_count": 0}

    # Find max without sorting
    max_frame = frames[0]
    for x in frames[1:]:
        if x > max_frame:
            max_frame = x

    present = set(frames)

    gaps: List[List[int]] = []
    missing_count = 0
    i = 1

    while i <= max_frame:
        if i not in present:
            start = i
            while i <= max_frame and i not in present:
                i += 1
            end = i - 1
            gaps.append([start, end])
            missing_count += (end - start + 1)
        else:
            i += 1

    # Longest gap
    longest_gap: Optional[List[int]] = None
    max_len = -1
    for s, e in gaps:
        length = e - s + 1
        if length > max_len:
            max_len = length
            longest_gap = [s, e]

    return {
        "gaps": gaps,
        "longest_gap": longest_gap,
        "missing_count": missing_count
    }

# Example
no_of_frames = [1, 2, 3, 5, 6, 10, 11, 16,27]
print(find_missing_ranges(no_of_frames))

