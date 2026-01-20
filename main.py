from parking_lot import ParkingLot
from vehicle import Vehicle
from utils import print_line

def main():
    parking_lot = ParkingLot(10)

    v1 = Vehicle("CAR1", "small")
    v2 = Vehicle("SUV1", "suv")
    v3 = Vehicle("CAR2", "small")

    parking_lot.park_vehicle(v1)
    parking_lot.park_vehicle(v2)
    parking_lot.park_vehicle(v3)

    print_line()
    parking_lot.display()

    print_line()
    parking_lot.exit_vehicle("SUV1")

    print_line()
    parking_lot.display()

if __name__ == "__main__":
    main()
