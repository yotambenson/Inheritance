class bird:
    def __int__(self):
        print("Bird is ready")
        
    def whoisThis(self):
        print("Bird")

    def swim(self):
        print("swim faster")

class penguin(bird):
    def __int__(self):
        super().__int__()
        print("Penguin is ready")

    def whoisThis(self):
        print("Penguin")

    def run(self):
        print("Run faster")

peggy = penguin()
peggy.whoisThis()
peggy.swim()
peggy.run()
