class Computer:

    def __init__(self, cpu, ram):
        self.cpu = cpu
        self.ram = ram

    def config(self):
        print("Config is", self.cpu, self.ram)

    def show(self):
        print(self.cpu, self.ram)


com1 = Computer("i5", 16)
com2 = Computer('Ryzen', 8)

com1.config()
com2.config()

com1.show()