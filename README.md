# TDD-BowlingGame Assignment 2 Software Engineering

Test-driven-development is a good practice to write test code prior to production code. As Robert C. Martin shows it impressively through a slideshow on [Bowling Game Kata](./Bowling%20Game%20Kata.ppt) and a video on [Clean Coders](https://cleancoders.com/episode/clean-code-episode-6-p2/show), it comprises repeating a cycle of writing some test code that fails, developing some production code that passes the test, and refactoring on both sides. 

Using inspiration from the slides and video linked above I will be providing a Python-based code with 4 cases 
o Test case 1: all zeros
o Test case 2: all strikes (perfect game)
o Test case 3: all spare
o Test case 4: Strike, Spare, Zero repeatedly (My own case)
I will be using Tkinter to create a GUI for this bowling game 

## Game Rules

Rules of the game are as Robert explains in *Bowling Game Kata.ppt*:
>The game consists of 10 frames as shown above.  In each frame the player has two opportunities to knock down 10 pins.  The score for the frame is the total number of pins knocked down, plus bonuses for strikes and spares.
>
>A spare is when the player knocks down all 10 pins in two tries.  The bonus for that frame is the number of pins knocked down by the next roll.  So in frame 3 above, the score is 10 (the total number knocked down) plus a bonus of 5 (the number of pins knocked down on the next roll.)
>
>A strike is when the player knocks down all 10 pins on his first try.  The bonus for that frame is the value of the next two balls rolled.
>
>In the tenth frame a player who rolls a spare or strike is allowed to roll the extra balls to complete the frame.  However no more than three balls can be rolled in tenth frame.

The challenge is to develop a class to compute the final score gained in a bowling game by a test-first approach that leads to thorough tests and clean code. The resulted *Game* class should have two methods: 

- *Roll:* Used to give fallen pins on each roll  
- *Score:* Called at the end of the game to get the final score


## Test Cases

Test Case 1: Ten Gutter Balls
| Frame | 1st | 2nd | 3rd | 4th | 5th | 6th | 7th | 8th | 9th | 10th |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Rolls | 0 &nbsp;&nbsp; 0 | 0 &nbsp;&nbsp; 0 | 0 &nbsp;&nbsp; 0 | 0 &nbsp;&nbsp; 0 | 0 &nbsp;&nbsp; 0 | 0 &nbsp;&nbsp; 0 | 0 &nbsp;&nbsp; 0 | 0 &nbsp;&nbsp; 0 | 0 &nbsp;&nbsp; 0 | 0 &nbsp;&nbsp; 0 |
|Score| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |

Test Case 2: Competitive Friend who plays Bowling all the time
| Frame | 1st | 2nd | 3rd | 4th | 5th | 6th | 7th | 8th | 9th | 10th |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Rolls | ✕ | ✕ | ✕ | ✕ | ✕ | ✕ | ✕ | ✕ | ✕ | ✕ |
|Score| 30 | 60 | 90 | 120 | 150 | 180 | 210 | 240 | 270 | **300** |


Test Case 3: Not so competitive but plays a lot of bowling as well 
| Frame | 1st | 2nd | 3rd | 4th | 5th | 6th | 7th | 8th | 9th | 10th |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Rolls | 5 &nbsp;&nbsp; 5 | 5 &nbsp;&nbsp; 5 | 5 &nbsp;&nbsp; 5 | 5 &nbsp;&nbsp; 5 | 5 &nbsp;&nbsp; 5 | 5 &nbsp;&nbsp; 5 | 5 &nbsp;&nbsp; 5 | 5 &nbsp;&nbsp; 5 | 5 &nbsp;&nbsp; 5 | 5 &nbsp;&nbsp; 5 &nbsp;&nbsp; 5 |
|Score| 15 | 30 | 45 | 60 | 75 | 90 | 105 | 120 | 135 | **150** |


Test Case 4: Me 
| Frame | 1st | 2nd | 3rd | 4th | 5th | 6th | 7th | 8th | 9th | 10th |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Rolls | ✕ | 5 &nbsp;&nbsp; 5 | 0 &nbsp;&nbsp; 0 | ✕ | 5 &nbsp;&nbsp; 5 | 0 &nbsp;&nbsp; 0 | ✕ | 5 &nbsp;&nbsp; 5 | 0 &nbsp;&nbsp; 0 | ✕ &nbsp;&nbsp; 5 &nbsp;&nbsp; 5 |
|Score| 20 | 35 | 35 | 50 | 65 | 65 | 80 | 95 | 95 | **110** |
