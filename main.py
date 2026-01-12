import random
import os
import time

def clear():
	os.system('cls' if os.name == 'nt' else 'clear')

class Entity:

    def __init__(self):
        self._is_alive = True
        self._spawn_another = False

    @property
    def is_alive(self):
        return self._is_alive
    
    @is_alive.setter
    def is_alive(self, b):
        self._is_alive = b
    
    def _check_surroundings(self, arr):
        surroundings = []
        row = 0
        col = 0

        for row_index, row_data in enumerate(arr): #enumerate get the index but also the value in the 2d arary
            for col_index, entity in enumerate(row_data):
                if entity == self:
                    row = row_index
                    col = col_index
        
        if row + 1 < len(arr):
            surroundings.append([arr[row + 1][col], "S"])
        
        if col + 1 < len(arr[0]):
            surroundings.append([arr[row][col + 1], "E"])

        if row - 1 >= 0:
            surroundings.append([arr[row - 1][col], "N"])

        if col - 1 >= 0:
            surroundings.append([arr[row][col - 1], "W"])
        
        return surroundings
    
    def interact(self, arr):
        surroundings = self._check_surroundings(arr)
        row = 0
        col = 0

        #copied from check surroundings
        for row_index, row_data in enumerate(arr): #enumerate lets me get the index but also the value in the 2d arary
            for col_index, entity in enumerate(row_data):
                if entity == self:
                    row = row_index
                    col = col_index

        free_spots = [s for s in surroundings if s[0] is None]

        if free_spots: #has stuff
            direction = random.choice(free_spots)[1]
            arr[row][col] = None
            if direction == "N":
                arr[row - 1][col] = self
            elif direction == "E":
                arr[row][col + 1] = self
            elif direction == "S":
                arr[row + 1][col] = self
            elif direction == "W":
                arr[row][col - 1] = self

    @property
    def spawn_another(self):
        return self._spawn_another
    
    @spawn_another.setter
    def spawn_another(self, b):
        self._spawn_another = b

    
class World:

    def __init__(self):
        self.asteroid_timer = random.randint(1, 2)
        columns = 100
        rows = 100
        self.world_array = [[None for i in range(columns)] for j in range(rows)]

        for i in range(100):
            self.world_array[random.randint(0, rows - 5)][random.randint(0, columns - 3)] = Dinosaur()
        
        for i in range(20):
            self.world_array[random.randint(0, rows - 1)][random.randint(0, columns - 1)] = Food()
        
        for i in range(5):
            self.world_array[random.randint(0, rows - 1)][random.randint(0, columns - 1)] = Asteroid()
        #print(self.world_array) debugging


    def run(self):
        while True:
            self.__update()


    def __update(self):
        entities_to_update = [entity for row in self.world_array for entity in row if entity is not None] #HELP MAKE IT SO THAT U DONT ACCIDENTALLY ITERATE OVER ONE TWICE

        for entity in entities_to_update:
            if entity.is_alive:
                entity.interact(self.world_array)
            else:
                self.__remove(entity)

            if entity.spawn_another:
                self.__spawn(entity)
                entity.spawn_another = False #after spawning another, make sure it doesnt again

        if self.asteroid_timer > 0:
            self.asteroid_timer -= 1
        else:
            self.__asteroid_spawn(Asteroid())
            self.__asteroid_spawn(Asteroid())
            self.asteroid_timer = random.randint(1, 2)
    
        self.__draw()
                    

    def __asteroid_spawn(self, e):
        spawned = False
        while not spawned:
            if e.size == 1:
                row = random.randint(0, len(self.world_array) - 1)
                col = random.randint(0, len(self.world_array[0]) - 1)

                self.world_array[row][col] = Asteroid() #nO CONDITION TO CHECK IF THERES NOTHIN GTHERE BC THE ASTEROID DONT CARE

                spawned = True
            elif e.size == 2:
                row = random.randint(0, len(self.world_array) - 2)
                col = random.randint(0, len(self.world_array[0]) - 2)

                self.world_array[row][col] = Asteroid()
                self.world_array[row + 1][col] = Asteroid()
                self.world_array[row + 1][col + 1] = Asteroid()
                self.world_array[row][col + 1] = Asteroid()

                spawned = True
            elif e.size == 3:
                row = random.randint(0, len(self.world_array) - 3)
                col = random.randint(0, len(self.world_array[0]) - 3)

                self.world_array[row][col] = Asteroid()
                self.world_array[row + 1][col] = Asteroid()
                self.world_array[row + 1][col + 1] = Asteroid()
                self.world_array[row][col + 1] = Asteroid()
                self.world_array[row][col + 2] = Asteroid()
                self.world_array[row + 1][col + 2] = Asteroid()
                self.world_array[row + 2][col + 2] = Asteroid()
                self.world_array[row + 2][col + 1] = Asteroid()
                self.world_array[row + 2][col] = Asteroid()

                spawned = True
            elif e.size == 4:
                row = random.randint(0, len(self.world_array) - 4)
                col = random.randint(0, len(self.world_array[0]) - 4)

                self.world_array[row][col] = Asteroid()
                self.world_array[row + 1][col] = Asteroid()
                self.world_array[row + 1][col + 1] = Asteroid()
                self.world_array[row][col + 1] = Asteroid()
                self.world_array[row][col + 2] = Asteroid()
                self.world_array[row + 1][col + 2] = Asteroid()
                self.world_array[row + 2][col + 2] = Asteroid()
                self.world_array[row + 2][col + 1] = Asteroid()
                self.world_array[row + 2][col] = Asteroid()
                self.world_array[row + 3][col] = Asteroid()
                self.world_array[row + 3][col + 1] = Asteroid()
                self.world_array[row + 3][col + 2] = Asteroid()
                self.world_array[row + 3][col + 3] = Asteroid()
                self.world_array[row][col + 3] = Asteroid()
                self.world_array[row + 1][col + 3] = Asteroid()
                self.world_array[row + 2][col + 3] = Asteroid()

                spawned = True
            elif e.size == 5:
                row = random.randint(0, len(self.world_array) - 5)
                col = random.randint(0, len(self.world_array[0]) - 5)

                self.world_array[row][col] = Asteroid()
                self.world_array[row + 1][col] = Asteroid()
                self.world_array[row + 1][col + 1] = Asteroid()
                self.world_array[row][col + 1] = Asteroid()
                self.world_array[row][col + 2] = Asteroid()
                self.world_array[row + 1][col + 2] = Asteroid()
                self.world_array[row + 2][col + 2] = Asteroid()
                self.world_array[row + 2][col + 1] = Asteroid()
                self.world_array[row + 2][col] = Asteroid()
                self.world_array[row + 3][col] = Asteroid()
                self.world_array[row + 3][col + 1] = Asteroid()
                self.world_array[row + 3][col + 2] = Asteroid()
                self.world_array[row + 3][col + 3] = Asteroid()
                self.world_array[row][col + 3] = Asteroid()
                self.world_array[row + 1][col + 3] = Asteroid()
                self.world_array[row + 2][col + 3] = Asteroid()
                self.world_array[row][col + 4] = Asteroid()
                self.world_array[row + 1][col + 4] = Asteroid()
                self.world_array[row + 2][col + 4] = Asteroid()
                self.world_array[row + 3][col + 4] = Asteroid()
                self.world_array[row + 4][col + 4] = Asteroid()
                self.world_array[row + 4][col] = Asteroid()
                self.world_array[row + 4][col + 1] = Asteroid()
                self.world_array[row + 4][col + 2] = Asteroid()
                self.world_array[row + 4][col + 3] = Asteroid()
                

                spawned = True



    def __spawn(self, e: Entity):
        spawned = False

        if isinstance(e, Dinosaur):
            while not spawned:
                row = random.randint(0, len(self.world_array) - 1)
                col = random.randint(0, len(self.world_array[0]) - 1)

                if (self.world_array[row][col] == None):
                    self.world_array[row][col] = Dinosaur()
                    spawned = True
    
        elif isinstance(e, Food):
            while not spawned:
                row = random.randint(0, len(self.world_array) - 1)
                col = random.randint(0, len(self.world_array[0]) - 1)

                if (self.world_array[row][col] == None):
                    self.world_array[row][col] = Food()
                    spawned = True

    def __remove(self, e: Entity):
        for row_index, row_data in enumerate(self.world_array): #enumerate lets me get the index but also the value in the 2d arary
            for col_index, entity in enumerate(row_data):
                if entity == e:
                    self.world_array[row_index][col_index] = None


    def __draw(self):
        clear()
        
        for row in self.world_array:
            for entity in row:
                if entity == None:
                    print("⬛️", end=" ")
                elif isinstance(entity, Food):
                    if entity.food_type == "plant":
                        print("🌱", end=" ")
                    else:
                        print("🥩", end=" ")
                elif isinstance(entity, Dinosaur):
                    print("🦕", end=" ")
                elif isinstance(entity, Asteroid):
                    print("🟫", end=" ")
            print()
        time.sleep(0.25)
        clear() #it kept printing two of the 2d arrays but when i clear it here it works


class Dinosaur(Entity):
    

    def __init__(self):
        self.health = random.randint(50, 80)
        self.energy = random.randint(50, 80)
        super().__init__()
        
        random_num = random.randint(0, 1)
        if random_num == 1:
            self.diet = "carnivore"
        else:
            self.diet = "herbivore" 

    def __eat(self, f):
        if (f.food_type == "meat" and self.diet == "carnivore") or (f.food_type == "plant" and self.diet == "herbivore"):
            if self.energy < 100:
                self.energy += f.nutritional_value
                self.health += f.nutritional_value // 2
                
            if self.energy > 100:
                self.energy = 100

            f.get_eaten()

        
    def __take_damage(self, asteroid):
        self.health -= asteroid.size * 10
        asteroid.get_destroyed()

    def interact(self, arr):
        surroundings = self._check_surroundings(arr)


        for row_index, row_data in enumerate(arr): #enumerate lets me get the index but also the value in the 2d arary
            for col_index, entity in enumerate(row_data):
                if entity == self:
                    row = row_index
                    col = col_index

        free_spots = [s for s in surroundings if isinstance(s[0], Food)] #IF THERES FOOD!

        if free_spots: #has stuff
            choice = random.choice(free_spots)
            direction = choice[1]
            self.__eat(choice[0])

            arr[row][col] = None
            if direction == "N":
                arr[row - 1][col] = self
            elif direction == "E":
                arr[row][col + 1] = self
            elif direction == "S":
                arr[row + 1][col] = self
            elif direction == "W":
                arr[row][col - 1] = self
        else:
            super().interact(arr) #if it cant eat, MOVE like the entity parent

        if self.health <= 0 or self.energy <= 0:
            self.is_alive = False
        else:
            self.energy -= 0.5
            self.health -= 0.2

        if self.health > 75 and self.energy > 75:
            self.spawn_another = True
            self.energy -= 25
            self.health -= 30
    

class Food(Entity):

    def __init__(self):
        random_num1 = random.randint(0, 1)
        if random_num1 == 1:
            self.food_type = "plant"
        else:
            self.food_type = "meat"
        
        self.nutritional_value = random.randint(5, 25)
        self.__growth_timer = random.randint(20, 30)
        super().__init__()

    @property
    def nutritional_value(self):
        return self._nutritional_value
    
    @property
    def food_type(self):
        return self._food_type
    
    @food_type.setter
    def food_type(self, type):
        self._food_type = type

    @nutritional_value.setter
    def nutritional_value(self, value):
        self._nutritional_value = value

    def get_eaten(self):
        self._is_alive = False

    def interact(self, arr):
        if self.__growth_timer > 0:
            self.__growth_timer -= 1
        else:
            self.spawn_another = True
            self.__growth_timer = random.randint(20, 30)

class Asteroid(Entity):

    def __init__(self):
        self.size = random.randint(1, 5)
        super().__init__()
        self.__death_timer = 2

    @property
    def size(self):
        return self._size
    
    @size.setter
    def size(self, size):
        self._size = size

    def interact(self, arr):
        if self.__death_timer > 0:
            self.__death_timer -= 1
        else:
            self.is_alive = False
            self.__death_timer = 2

    def get_destroyed(self):
        self.is_alive = False

if __name__ == "__main__":
    world = World()
    world.run()
        
