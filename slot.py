class Slot:
    def __init__(self, slot_id):
        self.slot_id = slot_id
        self.is_free = True
        self.vehicle_id = None

    def occupy(self, vehicle_id):
        self.is_free = False
        self.vehicle_id = vehicle_id

    def free(self):
        self.is_free = True
        self.vehicle_id = None
