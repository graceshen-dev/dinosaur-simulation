import random
import os #only use to clear terminal (not for pygame though)
import time

if __name__ == "__main__":
    run()

class World:

    def __init__(self):
        world_array = Entity[50][50] #make sure its not wrapping


    def run():

    def __update():
        for i in range(len(world_array)):
            for entity in range(len(world_array[i])):
                if entity.get_status():
                    entity.interact()
                else:
                    remove(entity)

                if entity.spawn_another:
                    spawn(entity)
                    


    def __spawn(e: Entity):
        spawned = False

        if isinstance(e, Dinosaur):
            while not spawned:
                row = randint(0, len(world_array) - 1)
                col = randint(0, len(world_array[0]) - 1)

                if (world_array[row][col] == null):
                    new_obj = Dinosaur()
                    world_array[row][col] = Dinosaur()
                    spawned = True
    
        elif isinstance(e, Food):
            while not spawned:
                row = randint(0, len(world_array) - 1)
                col = randint(0, len(world_array[0]) - 1)

                if (world_array[row][col] == null):
                    new_obj = Food()
                    world_array[row][col] = Food()
                    spawned = True

        elif isinstance(e, Asteroid):
            while not spawned:
                row = randint(0, len(world_array) - 1)
                col = randint(0, len(world_array[0]) - 1)

                if (world_array[row][col] == null):
                    new_obj = Asteroid()
                    world_array[row][col] = Asteroid()
                    spawned = True
        


    def __remove(Entity e):
        for i in range(len(world_array)):
            for entity in range(len(world_array[i])):
                if entity == e: #
                    world_array[i] = null

    def __draw():
        cls()
        for row in range(len(world_array)):
            for entity in range(len(world_array[i])):
                print(entity + " ")
            print("\n")

    def __tick():

    

class Entity:

    def __init__(self):
        is_alive = True
        spawn_another = False

    @property
    def is_alive(self):
        return self.is_alive
    
    @is_alive.setter
    def is_alive(self, bool b):
        self.is_alive = b
    
    def _check_surroundings(Entity[][] arr):
        surroundings = Entity[]

        return surroundings
    
    def interact(Entity[][] arr):
        hunger -= 0.5
        return
    
    @property
    def spawn_another(self):
        return self.spawn_another
    
    @spawn_another.setter
    def spawn_another(self, b):
        self.spawn_another = b

    



class Dinosaur(Entity):
    

    def __init__(self):
        self.health = 100
        self.hunger = 100
        super().__init__()
        
        random_num = random.randint(0, 1)
        if random_num == 1:
            self.diet = "carnivore"
        else:
            self.diet = "herbivore" 

    def __eat(Food f):
        if ((f.food_type == "meat" and self.diet == "carnivore") or (f.food_type == "plant" and self.diet == "herbivore")):
            if hunger < 100:
                hunger += f.nutritional_value
            
            if hunger > 100:
                hunger = 100

            f.get_eaten()

        
    def __take_damage(Asteroid a):
        health -= a.size * 10
        a.get_destroyed()

    def interact(Entity[][] arr)
        if health <= 0 or hunger <= 0:
            is_alive = False
        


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
        super().__init__()

    @property
    def nutritional_value(self):
        return self.nutritional_value
    
    @property
    def food_type(self):
        return self.food_type

    def get_eaten(self):
        self.is_alive(False)

    def interact(Entity[][] arr):
        return




class Asteroid(Entity):

    def __init__(self):
        self.size = random.randint(1, 5)
        super().__init__()

    def interact(Entity[][] arr):
        nearby_array = check_surroundings()
        for entity in nearby_array:
            if (entity)

    def get_destroyed():
        is_alive = False

    @property
    def size(self):
        return self.size
    
    def __land(Food f):

    
        
        

# peepeepoopooo -celine