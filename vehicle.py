class Vehicle:
    def __init__(self, vehicle_id, vehicle_type):
        self.vehicle_id = vehicle_id
        self.vehicle_type = vehicle_type  

    def required_slots(self):
        if self.vehicle_type == "small":
            return 1
        elif self.vehicle_type == "suv":
            return 2
        else:
            return 0
