from slot import Slot
from allocator import ParkingAllocator

class ParkingLot:
    def __init__(self, total_slots):
        self.slots = [Slot(i) for i in range(total_slots)]
        self.parked_vehicles = {}

    def park_vehicle(self, vehicle):
        required = vehicle.required_slots()
        indexes = ParkingAllocator.find_slots(self.slots, required)

        if indexes is None:
            print(f"No space available for {vehicle.vehicle_id}")
            return

        for i in indexes:
            self.slots[i].occupy(vehicle.vehicle_id)

        self.parked_vehicles[vehicle.vehicle_id] = indexes
        print(f"Vehicle {vehicle.vehicle_id} parked at slots {indexes}")

    def exit_vehicle(self, vehicle_id):
        if vehicle_id not in self.parked_vehicles:
            print("Vehicle not found")
            return

        for i in self.parked_vehicles[vehicle_id]:
            self.slots[i].free()

        del self.parked_vehicles[vehicle_id]
        print(f"Vehicle {vehicle_id} exited")

    def display(self):
        for slot in self.slots:
            status = "Free" if slot.is_free else f"Occupied({slot.vehicle_id})"
            print(f"Slot {slot.slot_id}: {status}")
