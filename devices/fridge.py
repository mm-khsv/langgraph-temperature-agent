class Fridge:

    def __init__(self):

        self.fridge_temperature = 4
        self.freezer_temperature = -18


    def set_temperature(self, device, temperature):

        if device == "fridge":
            self.fridge_temperature = temperature
            return True

        elif device == "freezer":
            self.freezer_temperature = temperature
            return True

        return False


    def get_temperature(self, device):

        if device == "fridge":
            return self.fridge_temperature

        elif device == "freezer":
            return self.freezer_temperature

        return None