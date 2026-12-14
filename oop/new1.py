class cab:
    def __init__(self, car_name, car_no ):
        self.car_name=car_name  
        self.car_no=car_no

    def status(self):
        print("Yout booking status")

class booking(cab):
    def __init__(self,car_name,car_no,booking_status):
        super().__init__(car_name, car_no)
            self.booking_status= booking_status 

    def confirm(self):
        print("you booking is conform and you status is")

my_booking= booking("XYZ", "BR01FR987", "Conform")

my_booking.confirm()
