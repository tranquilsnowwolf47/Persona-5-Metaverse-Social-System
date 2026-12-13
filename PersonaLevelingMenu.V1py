# Lvl 1 <5 EXP
# use int division and modulo for level ups
# for loops too


level_1_EXP_req = 5
level_2_EXP_req = 10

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
                   35:155,
                   36:160,
                   37:165,
                   38:170,
                   39:175,
                   40:180,
                   41:185,
                   42:190,
                   43:195,
                   44:200,
                   45:205,
                   46:210,
                   47:215,
                   48:220,
                   49:225,
                   50:230,
                   51:235,
                   52:240,
                   53:245,
                   54:250,
                   55:255,
                   56:260,
                   57:265,
                   58:270,
                   59:275,
                   60:280,
                   61:285,
                   62:290,
                   63:295,
                   64:300,
                   65:305,
                   66:310,
                   67:315,
                   68:320,
                   69:325,
                   70:330,
                   71:335,
                   72:340,
                   73:345,
                   74:350,
                   75:355,
                   76:360,
                   77:375,
                   78:380,
                   79:395,
                   80:400,
                   81:405,
                   82:410,
                   83:415,
                   84:420,
                   85:425,
                   86:430,
                   87:435,
                   88:440,
                   89:445,
                   90:450,
                   91:455,
                   92:460,
                   93:465,
                   94:470,
                   95:475,
                   96:480,
                   97:485,
                   98:490,
                   99:495}



name = "Aoi"
persona_name = "Arsene"
current_EXP_value = 0
next_required_EXP_value = 0
level = 1

default_exp_format = f"EXP: {current_EXP_value}/{next_required_EXP_value}"

#print(f"Name: {name}")
#print(f"Level: ")
#print(f"{default_exp_format}")

def get_persona_level():
    persona_level_input = int(input("Please enter the Persona's level: "))
    persona_EXP_input = int(input("Please enter the current EXP value for the current level: "))
    if persona_level_input in level_exp_chart:
        level = persona_level_input
        next_level_exp_requirement = level_exp_chart[level]
    if persona_EXP_input < 0:
        print("A negative EXP value is not valid")
    elif persona_EXP_input > 0:
        current_EXP_value = persona_EXP_input
    def display_persona_level_info():
        print("------------------------------------------------------------------")
        print(f"Persona Name: {persona_name}")
        print(f"Level: {persona_level_input}")
        print(f"EXP: {current_EXP_value}/{next_level_exp_requirement}")
        print("------------------------------------------------------------------")

    display_persona_level_info()

def get_phantom_level():
    pass
    #phantom_level_input = int(input())

    #print("Name:")
    #print(f"Level: {}")
    #print(f": {}")
    
def save_persona_info():
    with open("PersonaLevels.txt", "w") as file:
        file.write()


get_persona_level()
