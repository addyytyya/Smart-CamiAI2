ALL_ACR = ["ACR-1", "ACR-2", "ACR-3", "ACR-4", "ACR-5"]

TIME_SLOTS = [
    "09:00-10:00",
    "10:00-11:00",
    "11:00-12:00",
    "12:00-13:00",
    "14:00-15:00",
    "13:00-14:00",  # added missing slots
    "15:00-16:00",
    "16:00-17:00",
    "17:00-18:00"
]

TIMETABLE = {
    "Monday": {
        "11:00-12:00": ["ACR-2, ACR-3, ACR-4"],
        "12:00-13:00": ["ACR-2", "ACR-4"],
        "13:30-14:30": ["ACR-1, ACR-2, ACR-3, ACR-4, ACR-5"],
        "14:30-15:30": ["ACR-1, ACR-2, ACR-3, ACR-4, ACR-5"],
        "15:30-16:30": ["ACR-1, ACR-2, ACR-5"],
        "16:30-17:30": ["ACR-2, ACR-5"]
    },
    "Tuesday": {
        "11:00-12:00": ["ACR-1, ACR-2, ACR-3, ACR-4, ACR-5"],
        "12:00-13:00": ["ACR-1, ACR-2, ACR-3, ACR-4, ACR-5"],
        "13:30-14:30":  ["ACR-1, ACR-2, ACR-3, ACR-4"],
        "14:30-15:30": ["ACR-1, ACR-2, ACR-3, ACR-4"],
        "15:30-16:30": ["ACR-1, ACR-2"],
        "16:30-17:30": ["ACR-1, ACR-2"]
    },
    "Wednesday": {
        "10:00-11:00": ["ACR-4"],
        "11:00-12:00": ["ACR-4"],
        "14:00-15:00": ["ACR-5"]
    },
    "Thursday": {
        "09:00-10:00": ["ACR-2"],
        "10:00-11:00": ["ACR-3"],
        "11:00-12:00": ["ACR-5"]
    },
    "Friday": {
        "09:00-10:00": ["ACR-1"],
        "10:00-11:00": ["ACR-2"],
        "11:00-12:00": ["ACR-3"]
    }
}

def get_empty_acr_per_slot():
    # Final result: key = time slot, value = dict of day -> empty ACRs
    result = {}

    for slot in TIME_SLOTS:
        result[slot] = {}
        for day in TIMETABLE:
            occupied = TIMETABLE.get(day, {}).get(slot, [])
            # flatten and split comma-separated values
            occupied_flat = []
            for item in occupied:
                occupied_flat.extend([x.strip() for x in item.split(",")])
            empty = [room for room in ALL_ACR if room not in occupied_flat]
            result[slot][day] = empty

    return result

# Example usage
empty_rooms = get_empty_acr_per_slot()
for slot, days in empty_rooms.items():
    print(f"Time Slot: {slot}")
    for day, rooms in days.items():
        print(f"  {day}: {rooms}")
    print()

