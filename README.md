SPACE INVADERS - UNIVERSITY PROJECT

Project Summary/Overview
This project is part of my Computer Games Development Course at BNU. The goal of this project is to develop one of the 3 requirements of a game Space Invaders using Python and Pygame.

Individual Requirement: Alien Formation Movement
Goal:
Develop an alien formation that moves horizontally across the game window, reverses direction at the screen boundaries and moves down when changing direction.

Implementation:
- Created a formation of 15 aliens arranged in 3 rows and 5 columns.
- Used nested 'for' loops to create the formation.
- Used Pygame rectangles to represent the aliens.
- Stored the aliens in a Python list.
- Implemented horizontal movement in shared direction.
- Made the formation move down when it reverses direction.

Testing:
The initial prototype was tested in Pygame.
The aliens appeared in rows and columns, moved horizontally together, reversed direction at the screen boundaries and moved down when changing direction.

Future improvements:
- Replace the placeholder rectangles with the orignal alien images provided for this project.
- Continue testing and improving the movement behaviour.

Current Development Progress:
Alien System
The Alien system was at first developed using basic Pygame rectangles and procedural movement. Then I changed into an object-oriented structure using Python classes.
Features currently implemented:
- Alien class to represent individual aliens.
- AlienFormation class to manage groups of aliens.
- Generation of 15 aliens arranged in 3 rows and 5 columns.
- Horizontal movement across the screen.
- Screen boundary detection.
- Directional reversal when aliens reach the screen edges.
- Downward movement when changing direction.
- Integration with the main game loop.

Current Status:
The alien is working alongside the player movement system.

Next Development Goals:
- Implement random alien shooting.
- Introduce 3 different types of aliens.
- Increase aliens movement speed as their number decrease.
- Test and improve alien behaviour.

Alien Shooting System
Starting to work on a system that allows aliens to shoot

Features Implemented:
- Created an AlienBullet class.
- Implemented random alien selection for shooting.
- Bullets spawn from the selected alien's position.
- Implemented a downward bullet movement.
- Added bullet rendering using pygame.
- Added automatic removal of bullets once they leave the screen.
- Implemented a shooting interval of 1.5 seconds.

Current Status:
The alien formation and shooting systems are working successfully without complications alongside the existing player demonstration in the main game loop.

Next Development Goals:
- Introduce a random shooting intervals.
- Implement 3 different types of aliens.
- Increase alien movement speed as their number decrease.
- Improve and test alien behaviour.

Player Bullets (Testing support)
- Created a separate PlayerBullet class to test later the alien destruction.
- Player bullets are travelling upwards.
- Added a firing cooldown to control the rate of shooting.
- Limited the number of player bullets on the screen.
- Bullets are removed when they leave the screen.

Development Progress:
The alien formation, movement, three alien types and random shooting have been implemented and tested.
Player bullet functionality has also been added to support testing of alien destruction and collision detection.

Upcoming Development:
- Implement collision detection between player bullets and aliens.
- Remove aliens when they're succesfully hit.
- Increase alien movement speed as the number of alien decreases.

Features Implemented:
- Implemented collision detection between player bullets and aliens.
- Aliens are removed when succesfully hit by player bullets.
- Added a game over condition when aliens reach the bottom of the screen.
- Added a victory condition when all aliens are destroyed.

Testing so far:
The following features have been tested:
- Alien formation and movement, the number of aliens has increased to 35 in total (5 rows & 7 columns)
- Alien direction changes and downward movement.
- Random alien shooting.
- Player shooting.
- Bullet movement and removal when off-screen.
- Collision detection and alien destruction.
- Increasing alien speed as aliens are destroyed.
- Game-over condition when aliens reach the bottom.
- Player and alien interaction.
- Implemented the barrier class from my classmate into main.py.



