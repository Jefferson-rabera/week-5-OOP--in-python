# Superhero OOP Assignment Week 5, Python

A Python project demonstrating **Object-Oriented Programming (OOP)** principles—**Inheritance**, **Polymorphism**, and **Encapsulation**—using a fun superhero-themed example.

## Features
- **Base Class (`Superhero`)**: Defines core attributes (`name`, `secret_identity`, `power_level`) and an abstract `use_power()` method.
- **Subclasses (`IronMan`, `Speed`)**: Extend `Superhero` with unique power implementations.
- **Encapsulation**: Protected attributes (`_name`, `_power_level`) with controlled access via getters/setters.
- **Polymorphism**: Each hero overrides `use_power()` for custom behavior.

## Code Structure
```python
superhero_demo/
│── class.py      # Main class and subclasses
