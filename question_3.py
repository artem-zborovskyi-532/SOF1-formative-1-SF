ATOMS = {
    "H": {
        "name": "Hydrogen",
        "weight": 1.00797
    },
    "He": {
        "name": "Helium",
        "weight": 4.00260
    },
    "C": {
        "name": "Carbon",
        "weight": 12.011
    },
    "O": {
        "name": "Oxygen",
        "weight": 15.9994
    }
}

def molar_mass(molecule:list[tuple[str, int]]) -> float | None:
    mass = 0
    for m in molecule:
        if m[0] not in ATOMS:
            return None

        mass = mass + ATOMS[m[0]]["weight"] * m[1]
    return mass