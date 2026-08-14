def button(hand):
    """
    Pressing the machine with your hand.
    :param hand: using left or right hand to press the button
    :return: print("You pressed the button with your", hand, "hand")
    """
    print("You pressed the button with your", hand, "hand")
    return hand  #stores hand as something, left and right become that something

button("left")
button("right")


class Person:
    def __init__(self, name: str= "", dominant_hand: str= ""):
        self.name = name
        self.dominant_hand = dominant_hand

    def show_person(self):
        print("His name be", self.name)
        print("He is", self.dominant_hand, "handed")

jonny = Person(name="Jonny", dominant_hand="left")
jonny.show_person()




class Dog:  #named as a thing
    def __init__(self, name: str= "", health: str=""):  #constructor, define initial attributes
        self.name = name    #"self" becomes object name in the future
        self.health = health

#getters and setters for both attributes

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value: str):
        if not value.isalpha():
            raise ValueError("The name should not contain numbers.")  #prevents mistakes
        self.__name = value

    @property
    def health(self):
        return self.__health

    @health.setter
    def health(self, value: str):
        if not value.isalpha():
            raise ValueError("Describe health qualitatively.")
        self.__health = value

    def show_dog(self):  #methods are named as actions. later this'll do something when i call it
        print("His name be", self.name)
        print("He is", self.health)


#presentation to user, they enter dog's name and it displays to them

dog_name = input("Enter the dog's name: ")
dog_health = input("How are they doing?: ")

client_dog = Dog(name=dog_name, health=dog_health)

client_dog.show_dog()
















