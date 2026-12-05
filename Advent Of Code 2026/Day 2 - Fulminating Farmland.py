from collections import Counter

string = "roygbv"
count = 0
current = "r"
def count_spaces(s, p, c):
    length = 0
    i = s.index(p)
    i_curr = s.index(c)
    diff = i - i_curr
    str_slice = s[i_curr:i + 1]
    if i > i_curr:
        length = len(str_slice) - 1
    elif i < i_curr:
        if diff > 0:
            length = 6 - (len(str_slice))
        elif diff <= -1:
            length = 6 + diff
    else:
        length = 6
    return length

program = ("bvbbobyyvvrbbbyvoyrvoyrybrvyrrryrbyyyvbbyvyvyyvbvvrvyyyyvrvyyvvvyoobyovyyyrvoyorbrbvvoobbbrvbbroovvovrrorbyry"
           "ybbvorbbbyrryrrybvrvrvyrrvyrvbbrrobvrybovvvrrvyrybbroyrvrvovyvbororrbrybvyyvvvoybbvvybrbvvvryyrvrvbrvbybobyr"
           "oyovroovyvrvbyvbobryvoybvvvoobbbrvbovyobvobyvvvybyrvvbrrbbvyryobboybrovvrvyvvybbvrrvyyvrbvyyvvyvbovobbyyyvyv"
           "vbbybrvvyrrbbbbyyyvbbbyvyobybvvvrybrbvbvvyvyobybbvooovvrbvrbrrbvvoborroorvybyvvvvvryvovovoyvbvbyvobrvvyoyvbr"
           "rbvvryyybybybvvrbrbvyoyvovrbyvyrrbybyorvybbovyrybvybrvbobvryooyrbbobrybovvvbbvvvbrrrvyvyrrvrrrrryvryvbbrrvbr"
           "brrobrvyybvbovbrbvvrybybbvvbvbbybvoyovrvrvvbrovbrvyovobvvroboyyvyvvyvooboyyryvyvoyvyvobvoorvbybyovvybbyvyryv"
           "yvvvrbbvvrryrvyrbvybvbvyvoobvvrvvvyyorovbyvrvrvorovbrrovbyvvrryvyovrovoyyrryyyvoyrvybbvroyyyvvybyvbvovooyvvy"
           "ybooovvobyoyvyobyovrrbvbbybrbvyybvrvbovvvvvbrvvvvvbrbvvorvvbbbvvboryvvvbvvybovyvbvyrbryyvrvrvryobvbvororvvvr"
           "ovyyrvybobbvrrobbyrvbbvoyyrbyyrvvryvroybr")
dictionary = dict(Counter(program))
print(dictionary)
program = ("r" * dictionary.get("r") +
           "v" * dictionary.get("v") +
           "b" * dictionary.get("b") +
           "y" * dictionary.get("y") +
           "o" * dictionary.get("o"))
for letter in program:
    x = count_spaces(string, letter, current)
    print(letter, x)
    count += x
    current = letter
print(count)
