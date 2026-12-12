class Mobile:
    def __init__(self, volume):
        self.__volume = 0
        self.set_volume(volume)
    def get_volume(self):
        return self.__volume
    def set_volume(self, volume):
        if 0 <= volume <= 100:
            self.__volume = volume
        else:
            print("Volume must be between 0 and 100")

m = Mobile(40)
print(m.get_volume())
m.set_volume(85)
print(m.get_volume())
