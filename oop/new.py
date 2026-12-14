class Booking:
    def __init__(self, customer_name, car_no):
        self.customer_name= customer_name
        self.car_no = car_no

    def start(self):
        print("Booking conform Mr.",self.customer_name)
        print("you booking cab NO is:",self.car_no)

booking = Booking("Luther","BR01988")

booking.start()
