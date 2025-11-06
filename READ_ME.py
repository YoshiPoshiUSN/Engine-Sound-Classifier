
"""
Author: Hans Josef Rosland-Borlaug[258139]
Author: Hans Josef Rosland-Borlaug
startdate: 19.09.25
Last edit (date): 05.11.25

HOW TO USE:
    
    RUN: main.py 
    This will initiate the program    
    
   - check library requirements in the Function_validation module 
   - In order to run the heartbeat animation, you need to have VLC installed on system
    
    
Reflection:
    This project is mostly my own build, with addition from other students.
    Students with different backrounds and motivation. 
    
    I have spent a lot of my freetime creating GUI for tradingpurposes, but never created something for other users than myself. This was incredibly difficult and resulted in me moving the classes around 
    in different modules a lot. I wanted to separate the "base" GUI build from GUI helpers (button functions etc), but I am not happy with how it turned out, it is hard for anyone else but me to navigate and 
    debug. Which is a really important aspect of programming in enterprise.
    
    I also wanted to have classes in the modules that holds all the functions for running the different processes, but as I worked on this project in bulks, with several ongoing tasks it reflects the build in 
    its entire. I even started using camelCase at some point...... Did not bother changing it
    
    I have NO EXPERIENCE building code fit for others or "enterprise like code", so I called up a friend to help me (He taught me about wrappers), and he was friendly and gave me some pointers. How to structure code, and how to create a 
    well set up Config with getters so I could more easily create a unified config when implementing other models into the Interface. 
        
    This build include code, created by different individuals. When tying everything together, I needed to create a config-module that navigates pages to same root. The other models was not made with intent of "working" with a 
    unified config module. A lot of time went into figuring this out, luckily their models had either a local directories path where I could "comment" it out and replace them with my own. 
    Documentation is provided in the different modules. 
    
Improvements/Ideas after finished prototype(unformal):
    
        I will create some "Handy functions" that I might implement in the program if time allows it.
        These are both functions the program should have and definitely dont need (hehe). 
        As stated in my life philosophy somewhere: I NEVER GET BUGS IN MY CODE, THEY ARE INVOLUNTARY FEATURES. (Joke)
        
        I am thinking of implementing a loading wheel, that kinda locks other Gui featues(to avoid incompenent use/spamming buttons). Instead of fixing potential crashes, 
        just "Look at this wheel", and you might not do anything stupid.
        
         Also I want to make the interface more dynamic and fun.
        I would like to create a kind of "System status", that checks if everything is in place. I dont think its too much work considering I have created a Function_validation page and
        updated it along the way.
        
        Speaking of fun lets see how we can implement some animations into the GUI, I am thinking something that correspond with the different "Motor-states"
        I am thinking of using GRONK ai to create 10 images per state (Because your boy cannot draw for his life) and kinda "iterate/Loop" through them to create a animation. 
        I guess for the heartbeat model I can use some draw-tools to create some sort of heartbeat wave or import a video through pip VLC, but that is an unknown field to step into.
        
        Its really difficult to find a "PTE-angle" on this project. So when talking to the PTE student, I will try IF TIME, to create something that is useful for detecting heartbeat,
        and maybe give some info about the heart state. I really really really want to use ChatGPT API to create a "call and response ". Prompting chatGPT with some commands for how to behave.
        This is something similar to what I did in a earlier project with currencytrading. Not sure if its easy to accomplish when other people are running this program. Considering I might have to
        hardcode the API secret keys, as I am not hosting the program on a server, but I might do that if I feel like its worth a shot. (Going to check StackOverflow if it is possible to lock 
        parts of the code behind password security).
        
        My Config structure works well, but I ended up duplicating a few small functions like parseMelParams. 
        It would be better if everything imported directly from Config instead of having local copies spread across helpers.
        The drag & drop feature in the ImageModel tab technically exists, but I never fully finished wiring it up across different systems. I kind of gave up on it 
       
        i would love to make the MEL/TINY pipeline selectable with a small toggle button. Both methods are interesting to compare, and switching between them inside the GUI would be great for testing.
        Finally, the Heartbeat tab deserves more love (like hearts right). Right now it’s more of an info/demo page, 
        but the dream is to turn it into an actual mini pipeline that processes real PhysioNet recordings and visualizes their health classification results. 
        If I had the time, it would not be a big problem, because they have a great setup for training modules, and discussing results. On their website it looks like they have some challenges to get 
        the highest accuracy. (looks like everyone can participate). I will discuss this with PTE student.
      

Late Add ins/ Extensions

            - Need to work out how the mlp module creators gets the directories and replace them with unified path. (OK, Extremely confusing)
            - Based on testing against the same style as preprocessed images. Creating GUI so it can hold multiple pipelines.Adding a mel pipeline(REMOVED)
            - HEARTBEAT will be added late, and be programmed as a separate entity as much as possible to keep debugging easier for me. 
                - Having some problems with loading this module(FIXED)
                - Having problems with parMelParams (Duplicated, TEMP FIX, FIX IF TIME)
                - KILLSWITCH DOES NOT WORK AS INTENDED
                
            
            

"""












