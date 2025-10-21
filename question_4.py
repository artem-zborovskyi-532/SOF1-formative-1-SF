def encrypt(message:str, shifts:list[int], alphabet:str) -> str | None:
    if len(shifts) != len(message):
        return None
    
    for char in message:
        if char not in alphabet:
            return None
        
    for value in shifts:
        if value < 0 or value >= len(alphabet):
            return None
        
    res = ""

    for currentCharIndex, shift in enumerate(shifts):
        currentChar = message[currentCharIndex]
        newCharIndex = alphabet.index(currentChar) + shift
        if newCharIndex >= len(alphabet):
            newCharIndex = newCharIndex % len(alphabet)
        newChar = alphabet[newCharIndex]
        res += newChar

    return res