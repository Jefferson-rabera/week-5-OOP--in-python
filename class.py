# This code demonstrates key concepts of Inheritance, Polymorphism and Encapsulation all in one.

# creating a class superhero
class Superhero:
    def __init__(self, name, secret_identity, power_level):
        self._name = name  # Encapsulated (protected)
        self._secret_identity = secret_identity

        # protected (encapsulated) attribute
        self._power_level = power_level  

    # Methods to demonstrate Inheritance and Polymorphism
    def introduce(self):
        return f"I am {self._name}! (Secretly: {self._secret_identity})"

    def use_power(self):
        raise NotImplementedError("Subclasses must implement this!")  # Polymorphism

    # Encapsulation with property decorators
    @property
    def power_level(self):
        return self._power_level

    @power_level.setter
    def power_level(self, new_level):
        if 1 <= new_level <= 100:
            self._power_level = new_level
        else:
            print("Power level is above 90")

# Inheritance: Subclassing Superhero
class IronMan(Superhero):
    def __init__(self, name, secret_identity, power_level, armor_model):
        super().__init__(name, secret_identity, power_level)
        # Public attribute
        self.armor_model = armor_model  

    # Overriding the use_power method
    # Polymorphism
    def use_power(self):  
        return f"{self._name} activates {self.armor_model} armor! (Power: {self._power_level})"

# Another Subclass
class speed(Superhero):
    def use_power(self):  
        return f"{self._name} runs at light speed!  (Power: {self._power_level})"
    

# Another subclass
class kasongo(Superhero):
    def use_power(self):  
        return f"{self._name} lies uncontrellably, With Mouth Open, in broad Daylight! (Power: {self._power_level})"


# main execution block to demonstrate functionality
if __name__ == "__main__":
    iron_man = IronMan("Iron Man", "Simply Starks", 85, "Koti Moja")
    flash = speed("The Flash", "Simply Flash", 92)
    kasongo = kasongo("Kasongo", "Kasongo Arap Mashamba", 100)

    print(iron_man.introduce())

    # Calls Iron man's version
    print(iron_man.use_power())  

    print("\n" + flash.introduce())
    print(flash.use_power())  

   
    flash.power_level = 150  
    flash.power_level = 95
    print("\n" + flash.introduce())
    print(flash.use_power())


    kasongo.power_level = 100  
    print("\n" + kasongo.introduce())
    print(kasongo.use_power())

    