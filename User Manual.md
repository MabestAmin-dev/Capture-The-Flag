USER MANUAL:

    Starting the game:

        Before starting the game make sure you have python aswell as pymunk and pygame installed on your computer.
        Python is available to download to download online. For the two modules read the following file:
        tdde25-2021-projekt-sg3-d-04/ctf/README.md
        This will also give you the proper information for setting up the enviroment on your computer. The enviroment is mandatory for running the game.
        After you have done the previous steps of installing python, installing the modules and setting up the enviroment you can now start the game.
        The game is started by navigating to the proper folder named: "tdde25-2021-projekt-sg3-d-04" on your computer. After navigating to the folder you start your enviroment, see tdde25-2021-projekt-sg3-d-04/ctf/README.md, and then by running the following command: "python3 .\ctf\ctf.py" the game will start.

    Controls:

            Arrow up - Move forward
            Arrow down - Move backwards
            Left arrow - Rotate left
            Right arrow - Rotate right
            Space - Fire bullet
            Tab - Show scoreboard

    Counting Score/Score Screen/Scoreboard:

        The first feature is the counting score or in this game the scoreboard feature, where the player can press tab to open the scoreboard instead of it showing in the terminal. The Scoreboard feature was originally supposed to be the Score Screen feature but we modified it and made it better and easier for the player to use.

    Sound:

        In this feature we added sound to different event in the game, for example,
            - When a tank shoots, a clip of youtuber and streamer Tyler (Tyler1) Steikamp mimicking a machinegun is played.
            - When a tank hits a target, a famous sound snippet "Bing Bong" is played.
            - When a tank grabs the flag, a famous sound snippet of the pop-artist and rapper DaBaby's song VIBEZ is played.
            - The background music is The Imperial March made by John Williams also known as the Darth Vader's Theme.


    Hot seat multiplayer:

        The feature Hot seat multiplayer is for playing multiplayer on the same computer. When starting the game you will be able to choose if you want to play multiplayer or not. You are able to play two people at the same time on the same computer. 
        
        Controls for the second tank:

            W - Move forward
            S - Move backwards
            A - Rotate left
            D - Rotate right
            Left shift - Fire bullet
        
    Hit points:

        Tanks and also boxes have hit points meaning that they have to be hit multiple times to be destroyed. The amount of times boxes and tanks have to be hit to be destroyed can be changed in the file "tdde25-2021-projekt-sg3-d-04/ctf/gameobjects.py". The values that should be changed are: HP on line 147 and self.hp on line 312.


    Unfair Ai:

        The unfair Ai is modified from the original feature whereas the player now can choose between three different Ai difficulties instead of two,
            - Easy, the Ai movement and shooting speed isn't changed from the original stats
            - Medium, the Ai movement and shooting speed is increased by 30% from the original stats
            - Hard, the Ai movement and shooting speed is increased by 60& from the original stats


    Welcome screen:

        We have implemented a welcome screen to the game where you are able to choose the diffrent varibles in the game such as map, multiplayer, ai difficulty and also win condition. The usage of this feature is explained when you launch the game so just follow the instructions displayed on the screen.


    Additional win condition:

        We implemented three winning conditions for the player to choose from,

            Win Conditions:
            
                21 Round max - The player with the highest score after 21 rounds is crowned winner
                10 Min max - The player with the highest score after 10 minutes of game time is crowned winner
                8 score max - The player that first hits 8 score is crowned winner

Functionality explaination:
    A brief explaination of the funtionality of each file and how the main program calls them. (~1 page).
    
    gameobjects.py
        gameobjects.py is used for handling the diffrent gameobjects classes. In this file you can find object specific functions and variables that ctf.py
        uses for funcationality. For exemaple the function Tank.shoot is located within gameobjects.py, in the main program this function is used when
        a tank i supposed to shoot a bullet. In gameobjects.py you can also find variables, as named above, these variables are used in the main program
        in a bunch of ways. One exemple is when you set the diffuculity of the ai, to do this gameobjects.py is called and we change some variables within in 
        the Tank and Bullet class.
        
    ai.py
        The file ai.py is used for handling the ai part of our game. The ai is handled as a class so that we can bind diffrent functions and also variables to 
        the ai itself. Within the file you can find multiple functions that handle different sections of the ai, but the two main components of the ai is 
        handling the shooting and moving of the tank that the ai has been assigned to. The main programm only calls ai.py twice, the first is when we create the ai
        and bind it to the tanks. The second time is in the main loop, where we call AI.decide() which is the primary function of the ai class.
        The decide-function is the heartbeat of our ai, where all the other functions in the ai class is used. It results in if the tank should move and if it should fire.
    
    maps.py
        This file is used for defining diffrent maps for the game. In this file you can find: Map sizes, box positions, base positions and tank spawn positions.
        We use this file in the main program to define the current playing map, we also use it to spawn in diffrent objects such as tanks, bases and boxes.

    sound
        sound is a folder that stores all of the music, everything from sound snippets to background music which is henceforth used in ctf and gameobjects where we import the sound from the sound folder and implement them by using pygames mixer module.
        
    images.py
        The images.py file contains images that are used to display certain things on the game, for example the looks of different box types, flag, tanks and so on. The file is using a load_iamge function that loads an image from the data directory and then creating variables from the uploaded images which is later used in ctf.py and gameobjects.py.

    