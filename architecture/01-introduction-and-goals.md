# 1. Introduction and Goals

## 1.1 Purpose

The Mars Rover system is a command-driven application that allows a rover
operator to navigate a rover across a two-dimensional grid representing the
Martian surface. The operator issues movement commands through a
command-line interface. The system interprets each command, updates the
rover's position and orientation, enforces grid boundaries, and detects
obstacles.

This document describes the software architecture of the system following
the arc42 template and the C4 model.

## 1.2 Requirements Overview

The following functional requirements define the system's core behavior.

| ID   | Requirement                                                                 |
|------|-----------------------------------------------------------------------------|
| FR-1 | The rover starts at a given position (x, y) and faces a given direction.    |
| FR-2 | The rover moves forward and backward along its current orientation.         |
| FR-3 | The rover rotates left and right, changing its orientation by 90 degrees.   |
| FR-4 | The rover wraps around grid boundaries (toroidal grid).                     |
| FR-5 | The rover detects obstacles and halts before the blocked cell.              |
| FR-6 | The system reports the rover's final position, orientation, and any obstacle encountered. |
| FR-7 | The operator provides commands through a command-line interface.            |

## 1.3 Quality Goals

The following quality goals are the highest priorities for this architecture.
They are listed in descending order of importance.

| Priority | Quality Goal    | Motivation                                                                                   |
|----------|-----------------|----------------------------------------------------------------------------------------------|
| 1        | Correctness     | The rover must follow movement rules, boundary wrapping, and obstacle detection precisely.   |
| 2        | Testability     | Each component must be testable in isolation using the Python standard library.              |
| 3        | Maintainability | The codebase must be easy to understand and extend without large-scale restructuring.        |
| 4        | Simplicity      | The solution avoids unnecessary complexity and third-party dependencies.                     |

## 1.4 Stakeholders

| Role           | Concern                                                                  |
|----------------|--------------------------------------------------------------------------|
| Rover Operator | Sends movement commands and receives the rover's position and status.    |
| Developer      | Implements, tests, and maintains the system components.                  |
