import random
def backend_morals():
    alignment_num = random.randint(1, 5)
    alignment = ""
    if alignment_num == 1:
        alignment = "Good"
    elif alignment_num == 2 or alignment_num == 3:
        alignment = "Neutral"
    else:
        alignment = "Evil"
        
    return alignment

def backend_race():
    race_num = random.randint(1, 11)
    race_char = ""
    if race_num <= 5:
        race_char = "Human"
    elif race_num > 5 and race_num <= 8:
        race_char = "Elf"
    else:
        race_char = "Dwarf"
    return race_char

def backend_stats(stren, intel, wis, dext, constit, charis):
    stats_statement = print("So! Your Strength, Intelligence, Wisdom, Dexterity, Constitution and Charisma are: S| " + str(stren) + "|  I| " + str(intel) + "|  W|" + str(wis) + "|  D|" 
    + str(dext) + "|  CON|" + str(constit) + "| CHA|" + str(charis) + "|")
    return stats_statement

def backend_class(stren, intel, wis, dext):
    if stren >= intel and stren >= wis and stren >= dext:
        return "Fighter"
    elif intel >= wis and intel >= dext:
        return "Magician"
    elif wis >= dext:
        return "Cleric"
    else:
        return "Rogue"
    