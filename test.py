class Particle:
    def __init__(self, name, mass, charge, spin, speed):
        self.name = name
        self.mass = mass
        self.charge = charge
        self.spin = spin
        self.speed = speed
        self.energy = mass * 10

    def move(self):
        self.speed += 100
    
    def stop(self):
        self.speed = 0
    
    def accelerate(self):
        self.speed *= 2
    
    def info(self):
        return f"{self.name}, {self.mass}, {self._harge}, {self.spin}, {self.speed}"
    
    def change_energy(self, value):
        self.energy = value


class SubParticle(Particle):
    def __init__(self, mass, quark):
        self.quark = quark
        self.state = "stable"
        self.level = 1
        self.temp = 0
        self.power = mass * 5
    
    def decay(self):
        self.state = "decayed"
        self.level -= 1
    
    def set_state(self, new_state):
        self.state = new_state
    
    def info(self):
        return f"{super().info()}, {self.quark}, {self.state}"
    
    def upgrade(self):
        self.level += 1
    
    def calc_power(self):
        return self.power * self.level


class Photon(SubParticle):
    def __init__(self, frequency):
        self.mass = 0
        self.speed = 299792458
        self.spin = 1
        self.frequency = frequency
        self.wavelenght = self.speed / frequency
        self.energy = 6.626e-34 * frequency
        self.momentum = 0

    
    def change_polarization (self):
        if self.polarization == "horisontal":
            self.polarization = "vertical"
        else:
            self.polarization = "horisontal"
    
    def shift_frequency(self):
        self.frequency += delta
        self.wavelenght = self.speed / self.frequency
        self.energy = 6.626e-34 * self.frequency
    
    def calc_momentum(self):
        self.momentum = self.energy / self.speed
        return self.momentum


ph = Photon(5.4e14)

