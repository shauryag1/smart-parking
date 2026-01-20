class ParkingAllocator:

    @staticmethod
    def find_slots(slots, required):
        count = 0
        start_index = -1

        for i in range(len(slots)):
            if slots[i].is_free:
                if count == 0:
                    start_index = i
                count += 1
                if count == required:
                    return list(range(start_index, start_index + required))
            else:
                count = 0

        return None
