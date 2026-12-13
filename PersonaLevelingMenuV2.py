class PersonaLevelingMenu:
    def __init__(self, persona_name, persona_level, current_EXP, EXP_to_next_level, ):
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

    # Setters
    # ----------------------------------------
    def set_persona_name(self):
        if self

    

class PhantomThiefLevlingMenu(PersonaLevelingMenu):
    def __init__(self, name, current_EXP, EXP_to_next_level, level):
        self.__name = name
        self.__current_EXP = current_EXP
        self.__EXP_to_next_levl = EXP_to_next_level
        self.__level = level

    
