# segmentation_translation.py

segments = {
    0: {"base": 1000, "limit": 300},
    1: {"base": 2000, "limit": 400},
    2: {"base": 3000, "limit": 500}
}

def translate(segment_number, offset):
    if segment_number not in segments:
        print("Invalid segment number")
        return
    segment = segments[segment_number]
    if offset < segment["limit"]:
        physical_address = segment["base"] + offset
        print(f"Logical Address (Segment {segment_number}, Offset {offset}) -> Physical Address {physical_address}")
    else:
        print("Error: Offset exceeds segment limit")

# Example translations
translate(0, 120)   # Valid
translate(1, 350)   # Valid
translate(2, 600)   # Invalid (offset > limit)
