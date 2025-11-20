runtime_model = """

clock:Clock {
    time = 0;
}

worldstate:WorldState {
    collected_points = 0;
}

hero1state:CreatureState {
    moved = False;
}

monster1state:CreatureState {
    moved = False;
}

:hasWorldState (world1 -> worldstate)
:hasCreatureState (hero1 -> hero1state)
:hasCreatureState (monster1 -> monster1state)
"""