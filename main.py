import random
import os
import time

if __name__ == "__main__":


class World:
    world_array = Entity[][]

    def __update():
        for i in range(len(world_array)):
            if #its alive
                interact()

    def __spawn(Entity e):
        for i in range(len(world_array)):
            if #get_spawn_another() is true for the entity:
                #find spot and add it

    def __remove(Entity e):
        #iterate through 2d array:
            #if found e, replace with null

    def __draw():

    def __tick():

    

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
    
    @property
    def spawn_another(self):
        return self.spawn_another
    
    def set_spawn_another(bool b):
        spawn_another = b
    



class Dinosaur(Entity):
    health = 100
    hunger = 100
    diet = ""

    def __init__(self):
        
        random_num = random.randint(0, 1)
        if random_num == 1:
            self.diet = "carnivore"
        else:
            self.diet = "herbivore"

    def __eat(Food f):

    def __take_damage(Asteroid a):
        health -= a.size


class Food(Entity):
    food_type = ""
    nutritional_value = 0

    def __init__(self):
        random_num1 = random.randint(0, 1)
        if random_num1 == 1:
            self.food_type = "plant"
        else:
            self.food_type = "meat"
        
        self.nutritional_value = random.randint(5, 25)


class Asteroid(Entity):
    size = 0

    def __init__(self):
        self.size = random.randint(1, 5)

    def get_destroyed():
        is_alive = False

    @property
    def size(self):
        return self.size
    
        
        

# peepeepoopooo -celine