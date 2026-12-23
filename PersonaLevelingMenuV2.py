class PersonaLevelingMenu:
    def __init__(self, persona_name="", persona_level=0, current_EXP=0, EXP_to_next_level=0):
        self.persona_name = persona_name
        self.__persona_level = persona_level
        self.__current_EXP = current_EXP
        self.__EXP_to_next_levl = EXP_to_next_level

    level_exp_chart = {1:5,
                   2:10,
                   3:15,
                   4:20,
                   5:25,
                   6:30,
                   7:35,
                   8:40,
                   9:45,
                   10:50,
                   11:55,
                   12:60,
                   13:65,
                   14:70,
                   15:75,
                   16:80,
                   17:85,
                   18:90,
                   19:95,
                   20:100,
                   21:105,
                   22:110,
                   23:115,
                   24:120,
                   25:125,
                   26:130,
                   27:135,
                   28:140,
                   29:145,
                   30:150,
                   31:155,
                   32:160,
                   33:165,
                   34:170,
                   35:175,
                   36:180,
                   37:185,
                   38:190,
                   39:195,
                   40:200,
                   41:205,
                   42:210,
                   43:215,
                   44:220,
                   45:225,
                   46:230,
                   47:235,
                   48:240,
                   49:245,
                   50:250,
                   51:255,
                   52:260,
                   53:265,
                   54:270,
                   55:275,
                   56:280,
                   57:285,
                   58:290,
                   59:295,
                   60:300,
                   61:305,
                   62:310,
                   63:315,
                   64:320,
                   65:325,
                   66:330,
                   67:335,
                   68:340,
                   69:345,
                   70:350,
                   71:355,
                   72:360,
                   73:375,
                   74:380,
                   75:395,
                   76:400,
                   77:405,
                   78:410,
                   79:415,
                   80:420,
                   81:425,
                   82:430,
                   83:435,
                   84:440,
                   85:445,
                   86:450,
                   87:455,
                   88:460,
                   89:465,
                   90:470,
                   91:475,
                   92:480,
                   93:485,
                   94:490,
                   95:495,
                   96:500,
                   97:505,
                   98:510,
                   99:515}

    # Getters
    # --------------------------------------
    # Persona name getter
    def get_persona_name(self):
        return self.persona_name
    
    # Persona level getter
    def get_persona_level(self):
        return self.__persona_level
    
    # Persona current EXP getter
    def get_current_EXP(self):
        return self.__current_EXP
    
    # Persona EXP to next level getter
    def get_EXP_to_next_level(self):
        return self.__EXP_to_next_levl
    
    # Returns the full data of the Persona
    def get_persona_info(self):
        return f"""------------------------------------------------------------------
        Name: {self.get_persona_name()}
        Level: {self.get_persona_level()}
        EXP: {self.get_current_EXP()}/{self.get_EXP_to_next_level}
                ------------------------------------------------------------------"""


    # Setters
    # ----------------------------------------
    def set_persona_name(self):
        try:
            # Get the name of the Persona from user input
            persona_name_input = input("Please enter the name of the Persona: ")
            # If the user enters an empty string, then raise an exception
            if persona_name_input == "":
                raise ValueError("Error-- you cannot enter an empty string. Please try again.")
            # If there's no discrepancies than set the Persona name to the user's input
            else:
                # Sets the Persona name to the user input 
                self.persona_name = persona_name_input
        except ValueError:
            print("Error-- please enter a valid string.")

    # Setter for the current Persona level and EXP to next requirement
    def set_persona_level(self):
        try:
            # Get the Persona's level from user input
            persona_level_input = int(input("Please enter the Persona's level: "))
            # If the user entered a number that isn't 1-99,
            if persona_level_input not in PersonaLevelingMenu.level_exp_chart:
                raise ValueError("Error-- you did not enter a valid number. Please try again.")
            else:
                # Set the level to the user input
                self.__level = persona_level_input
                # Create a variable of the next level EXP value based on the value of the key from user input
                next_level_exp_requirement = PersonaLevelingMenu.level_exp_chart[self.__level]
                # Set next level EXP requirement based on the input to the constructor attribute
                self.__EXP_to_next_levl = next_level_exp_requirement
        except ValueError:
            print("Error-- you did not enter a valid number. Please try again.")

    # Setter for the current EXP value
    # If the user enters a number less than 0 then refuse input
    # If the user enters a valid number, then set the current EXP 
    def set_current_EXP(self):
        try:
            persona_EXP_input = int(input("Please enter the current EXP value for the current level: "))
            # If the user enters a negative number, raise an exception
            if persona_EXP_input < 0:
                print("A negative EXP value is not valid")
            # If there's no discrepancies then set the current EXP value of the Persona to the user's input
            else:
                persona_EXP_input = self.__current_EXP
        except ValueError:
            print("Error-- please enter a valid number.")
                

    

class PhantomThiefLevlingMenu(PersonaLevelingMenu):
    def __init__(self, name="",  level=0, current_EXP=0, EXP_to_next_level=0):
        self.__name = name
        self.__level = level
        self.__current_EXP = current_EXP
        self.__EXP_to_next_levl = EXP_to_next_level
       
