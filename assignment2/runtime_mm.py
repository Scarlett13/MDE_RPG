runtime_mm = """
Clock: Class{
    abstract = False;
    lower_cardinality = 1;   # exactly one in the runtime model
    upper_cardinality = 1;
}
Clock_time: AttributeLink (Clock -> Integer) {
    name = "time";
    optional = False;
}

# ------------- BEGIN STATES -------------
States: Class{
    abstract = True;
}

WorldState:Class {
    abstract = False;
    lower_cardinality = 1;   # exactly one in the runtime model
    upper_cardinality = 1;
    constraint = ```
        get_slot_value(this, "collected_points") >= 0
    ```;
}

WorldState_collected_points: AttributeLink (WorldState -> Integer) {
    name = "collected_points";
    optional = False;
}

:Inheritance (WorldState -> States)

hasWorldState: Association (World -> WorldState) {
  source_lower_cardinality = 1;  
  source_upper_cardinality = 1;  # one World
  target_lower_cardinality = 1;  
  target_upper_cardinality = 1;  # exactly one WorldState
}

CreatureState:Class {
    abstract = False;
}

CreatureState_moved: AttributeLink (CreatureState -> Boolean) {
    name = "moved";
    optional = False;
}

:Inheritance (CreatureState -> States)

hasCreatureState: Association (Character -> CreatureState) {
  source_lower_cardinality = 1;  
  source_upper_cardinality = 1;  # one Character
  target_lower_cardinality = 1;  
  target_upper_cardinality = 1;  # exactly one CreatureState
}
# ------------- END STATES -------------

noCreatureOnObstacle: GlobalConstraint {
        constraint = ```
            valid = True
            
            for _, character in get_all_instances("Character"):
                association = get_outgoing(character, "characterAtTile")
                if association:
                    # print(association)
                    test_association = association[0]
                    target_tile = get_target(test_association)
                    is_obstacle = is_instance(target_tile, "Obstacle")
                    if is_obstacle:
                        valid = False
                
            valid
        ```;
    }
"""