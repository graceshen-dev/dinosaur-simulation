## Age of Dinosaurs Simulation

A terminal-based ecosystem simulation in Python. Dinosaurs roam a 20×20 grid, hunt for food, reproduce, and try to survive asteroid strikes.

📄 **Read the full design here:** [Project Architectural Design](https://docs.google.com/document/d/14zqVwkGHZQ9sUMczCH6xIeMAsH00awu9hkvTYGvY72M/edit?usp=sharing)

### How it works

The world starts with 20 dinosaurs, 30 food sources, and 3 asteroids. Every 0.25 seconds, each entity takes a turn:

- 🦕 **Dinosaurs** are either herbivores or carnivores. They eat matching food nearby or wander to an open cell. They lose energy and health each turn, and reproduce once they're healthy enough.
- 🌱 🥩 **Food** is either plant or meat, and it regrows over time.
- 🟫 **Asteroids** land on the grid, then disappear after a couple of turns.

### Design

The simulation is built around a shared `Entity` base class. `Dinosaur`, `Food`, and `Asteroid` inherit from it and define their own behaviour, while the `World` class runs the main loop and manages the grid.

See the [design doc](https://docs.google.com/document/d/14zqVwkGHZQ9sUMczCH6xIeMAsH00awu9hkvTYGvY72M/edit?usp=sharing) for class diagrams and more detail.

### Run it

Requires Python 3. No extra packages needed.

```bash
python main.py
```

Press `Ctrl + C` to stop.
