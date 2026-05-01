class Device:
    def __init__(self, brand, power, warranty):
        self.brand = brand
        self.power = power
        self.warrantly = warranty

    def turn_on(self):
        print(f"{self.brand} yoqildi")


class Phone(Device):
    def __init__(self, brand, power, warranty, model, sim_count):
        super().__init__(brand, power, warranty)
        self.model = model
        self.sim_count = sim_count

    def turn_on(self):
        super().turn_on()
        print(f"Model: {self.model}")
        print(f"Sim_count: {self.sim_count}")


p1 = Phone("iPhone", 128, 3, "Apple", 2)
p1.turn_on()
