class flower:
    name = "Jasmine"
    colour = "White"

    def getInfo(self):
        print(f"I like {self.name} flower and it's colour is {self.colour}")

    @staticmethod   # This allows the function to be called used using any parameters .
    def more():
        print("Buy some flower's mam !")

jasmine = flower()
jasmine.getInfo()
jasmine.more()