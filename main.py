import random
import os
import time

class Main:

class World:
    world_array = Entity[][]

class Entity:
    is_alive = True
    spawn_another = False

    def __init__(self):
        is_alive = True
        spawn_another = False

    def get_status():
        return is_alive
    
    def interact(Entity[][] arr):
        return
    
    def get_spawn_another():
        return spawn_another
    
    def set_spawn_another(bool b):
        spawn_another = b
    



class Dinosaur:
    health = 100
    hunger = 100
    diet = ""

    def __init__(self):
        random_num = random.randint(0, 1)
        if random_num == 1:
            self.diet = "carnivore"
        else:
            self.diet = "herbivore"


class Food:
    food_type = ""
    nutritional_value = 0

    def __init__(self):
        random_num1 = random.randint(0, 1)
        if random_num1 == 1:
            self.food_type = "plant"
        else:
            self.food_type = "meat"
        
        self.nutritional_value = random.randint(5, 25)


class Asteroid:
    size = 0

    def __init__(self):
        self.size = random.randint(1, 5)
        
        

# peepeepoopooo -celine