# Super Mario Bros - Pyxel Engine Clone

An Object-Oriented implementation of the classic Super Mario Bros game, built entirely in Python using the `pyxel` retro game engine.

## 🎯 Objective
The goal of this project was to understand and replicate the core mechanics of 2D platformers from scratch. This involved managing game states, implementing custom physics (gravity, acceleration), and building a robust collision detection system without relying on high-level physics engines.

## 🚀 What is Achieved
- **Custom Physics Engine:** Developed a gravity and jumping mechanic that mimics the original game's feel, allowing for variable jump heights based on button hold duration.
- **Advanced Collision Detection:** Implemented AABB (Axis-Aligned Bounding Box) collision logic to handle interactions with platforms, blocks, and enemies accurately from all four sides.
- **Object-Oriented Architecture:** The entire game is structured using OOP principles, with dedicated classes for `Mario`, `Goomba`, `Koopa`, and various inanimate objects, ensuring scalable and maintainable code.
- **State Management:** Mario seamlessly transitions between different states (small, big, running, jumping, hit) with corresponding sprite animations and hitbox adjustments.

## 🛠️ Tools & Technologies
- **Language:** Python 3.x
- **Game Engine:** `pyxel` (A retro 8-bit game engine for Python, perfect for creating pixel-perfect vintage games).
- **Paradigms:** Object-Oriented Programming (OOP), State Machines.

## 📖 Usage Guide

### Prerequisites
You will need Python 3 installed on your system. It is recommended to use a virtual environment.

```bash
# Install the required game engine
pip install pyxel
```

### Running the Game
Navigate to the repository folder and execute the main Python script:

```bash
python main.py
```

### Controls
- **Right / Left Arrows:** Move Mario horizontally.
- **Up Arrow:** Jump.
- *Hint: Jump on enemies to defeat them, and hit question mark blocks from below to reveal items!*

---
*Note: This project was developed as a final university programming assignment to demonstrate proficiency in Python and software design patterns.*
