import random
import os #only use to clear terminal (not for pygame though)
import time



def clear():
	os.system('cls' if os.name == 'nt' else 'clear')

#CHECK TO MAKE SURE NOT NULL/NONE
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

        for row_index, row_data in enumerate(arr): #enumerate lets me get the index but also the value in the 2d arary
            for col_index, entity in enumerate(row_data):
                if entity == self:
                    row = row_index
                    col = col_index
        
        #recheck this logic
        if row + 1 < len(arr):
            surroundings.append([arr[row + 1][col], "S"])

            #if col + 1 < len(arr[0]):
                #surroundings.append(arr[row + 1][col + 1])

            #if col - 1 > 0:
                #surroundings.append(arr[row + 1][col - 1])
        
        if col + 1 < len(arr[0]):
            surroundings.append([arr[row][col + 1], "E"])

            #if row - 1 > 0:
                #surroundings.append(arr[row - 1][col + 1])

        if row - 1 >= 0:
            surroundings.append([arr[row - 1][col], "N"])

            #if col - 1 > 0:
                #surroundings.append(arr[row - 1][col - 1])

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


        '''OLD (IM PRETTY SURE THIS WAS CAUSING THE ERROR)
        can_move = False
        for i in range(len(surroundings)):
            if surroundings[i][0] is None:
                can_move = True

        if can_move:
            moved = False
            while not moved:
                index = random.randint(0, len(surroundings) - 1)
                
                if (surroundings[index][0] == None):
                    direction = surroundings[index][1]
                    arr[row][col] = None
                    if direction == "N":
                        arr[row - 1][col] = self
                    elif direction == "E":
                        arr[row][col + 1] = self
                    elif direction == "S":
                        arr[row + 1][col] = self
                    elif direction == "W":
                        arr[row][col - 1] = self
                    
                    moved = True
        '''
        
    
    @property
    def spawn_another(self):
        return self._spawn_another
    
    @spawn_another.setter
    def spawn_another(self, b):
        self._spawn_another = b

    
class World:

    def __init__(self):
        columns = 10
        rows = 10
        self.world_array = [[None for i in range(columns)] for j in range(rows)]
        self.world_array[0][0] = Dinosaur()
        self.world_array[9][9] = Food()
        self.world_array[5][5] = Asteroid()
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
    
        self.__draw()
                    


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

        elif isinstance(e, Asteroid):
            while not spawned:
                row = random.randint(0, len(self.world_array) - 1)
                col = random.randint(0, len(self.world_array[0]) - 1)

                if (self.world_array[row][col] == None):
                    self.world_array[row][col] = Asteroid()
                    spawned = True
        

    def __remove(self, e: Entity):
        for row_index, row_data in enumerate(self.world_array): #enumerate lets me get the index but also the value in the 2d arary
            for col_index, entity in enumerate(row_data):
                if entity == e:
                    self.world_array[row_index][col_index] = None


    def __draw(self):
        clear()
        #edit:
        for row in self.world_array:
            for entity in row:
                if entity == None:
                    print("⬛️", end=" ")
                elif isinstance(entity, Food):
                    print("🟩", end=" ")
                elif isinstance(entity, Dinosaur):
                    print("🟥", end=" ")
                elif isinstance(entity, Asteroid):
                    print("🟫", end=" ")
            print()
        time.sleep(1)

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
        if ((f.food_type == "meat" and self.diet == "carnivore") or (f.food_type == "plant" and self.diet == "herbivore")):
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
            #nO THIS DOESNT WORK CAUSE THEY START WITH 100 HEALTH

        #maybe add timer
        
        
        


class Food(Entity):

    def __init__(self):
        random_num1 = random.randint(0, 1)
        if random_num1 == 1:
            self.food_type = "plant"
        else:
            self.food_type = "meat"
        
        self.nutritional_value = random.randint(5, 25)
        self.__growth_timer = random.randint(5, 10)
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
            self.__growth_timer = random.randint(5, 10)




class Asteroid(Entity):

    def __init__(self):
        self.size = random.randint(1, 5)
        super().__init__()
        self.__spawn_timer = random.randint(1, 5)
        self.__death_timer = 2

    @property
    def size(self):
        return self._size
    
    @size.setter
    def size(self, size):
        self._size = size

    def interact(self, arr):
        nearby_array = self._check_surroundings(arr)

        if self.__spawn_timer > 0:
            self.__spawn_timer -= 1
        else:
            self.spawn_another = True
            self.__spawn_timer = random.randint(5, 10)

        if self.__death_timer > 0:
            self.__death_timer -= 1
        else:
            self.is_alive = False
            self.__death_timer = 2

    def get_destroyed(self):
        self.is_alive = False

  
    
    #def __land(Food f):
    

    

if __name__ == "__main__":
    world = World()
    world.run()
        

# peepeepoopooo -celine