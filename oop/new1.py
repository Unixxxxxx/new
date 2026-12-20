
class cab:
    def __init__(self, car_name, car_no):
        self.car_name = car_name
        self.car_no = car_no

    def status(self):
        print("Your booking status")

# Child class
class booking(cab):
    def __init__(self, car_name, car_no, booking_status):
        super().__init__(car_name, car_no)
        self.booking_status = booking_status

    def confirm(self):
        print("Your booking is confirmed!")
        print("Car Name:", self.car_name)
        print("Car Number:", self.car_no)
        print("Booking Status:", self.booking_status)


# Object
my_booking = booking("XYZ", "BR01FR987", "Confirmed")

my_booking.confirm()

