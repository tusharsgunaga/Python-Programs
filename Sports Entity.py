class Sports:
    def __init__(self, name, sport, age, team):
        self.name = name
        self.sport = sport
        self.age = age
        self.team = team
    def display(self):
        print("Name: ", self.name)
        print("Sport: ", self.sport)
        print("Age: ", self.age)
        print("Team: ", self.team)
    def play(self):
        print(self.name, "is playing", self.sport )
s1 = Sports("Virat Kohli", "Cricket", 36, "India")
s1.display()
s1.play()