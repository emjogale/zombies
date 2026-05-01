class Survivor:
    def __init__(self, name):
        self.is_alive = True
        self.name = name
        self.wounds = 0
        self.actions = 3
        self.equipment = []

    def gets_attacked(self, num_of_attacks):
        if num_of_attacks < 0:
            raise RuntimeError('Attacks cannot be negative.')

        if num_of_attacks >= 2:
            self.wounds = 2
            self.is_alive = False
        else:
            self.wounds = num_of_attacks

    def add_equipment(self, item):
        if len(self.equipment) < 5:
            print("HERERER")
            for key, value in self.equipment:
                self.equipment[key] = value