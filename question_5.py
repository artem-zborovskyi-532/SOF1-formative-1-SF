def molecule_to_list(molecule:str) -> list[tuple[str, int]] | None:
    alphabet_upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    if molecule[0] not in alphabet_upper:
        return None

    for char in molecule:
        if char.isalnum() == False:
            return None
        
    res = []
        
    symbol = ""
    number = ""
    atom = []

    for i in range(len(molecule)):
        currentChar = molecule[i]
        if currentChar.isalpha() == True:
            symbol += currentChar
            if symbol[0].islower() == True:
                return None
            if i != (len(molecule) - 1):
                nextChar = molecule[i + 1]
                if nextChar.isalpha() == True and nextChar.isupper() == True:
                    atom = [symbol, 1]
                    res.append(tuple(atom))
                    atom = []
                    symbol = ""
                elif nextChar.isnumeric() == True:
                    atom.append(symbol)
                    symbol = ""
            else:
                atom = [symbol, 1]
                res.append(tuple(atom))
                atom = []
                symbol = ""
        else:
            number += currentChar
            if i != (len(molecule) - 1):
                nextChar = molecule[i + 1]
                if nextChar.isalpha() == True:
                    atom.append(int(number))
                    res.append(tuple(atom))
                    atom = []
                    number = ""
            else:
                atom.append(int(number))
                res.append(tuple(atom))
                atom = []
                number = ""

    return res