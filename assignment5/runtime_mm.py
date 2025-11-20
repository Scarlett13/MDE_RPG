runtime_mm = """
Clock: Class{
    abstract = False;
    lower_cardinality = 1;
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
    lower_cardinality = 1;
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
  source_upper_cardinality = 1;
  target_lower_cardinality = 1;
  target_upper_cardinality = 1;
}

CreatureState:Class {
    abstract = False;
}

CreatureState_moved: AttributeLink (CreatureState -> Boolean) {
    name = "moved";
    optional = False;
}
:Inheritance (CreatureState -> States)

hasCreatureState: Association (Creature -> CreatureState) {
  source_lower_cardinality = 1;
  source_upper_cardinality = 1;
  target_lower_cardinality = 1;
  target_upper_cardinality = 1;
}
# ------------- END STATES -------------

heroHasItem: Association (Hero -> Item) {
    constraint = ```
        is_valid = True

        item = get_target(this)
        item_association = get_outgoing(item, "itemAtTile")

        if item_association:
            # Item is still on a Tile -> cannot be in inventory
            is_valid = False

        is_valid
    ```;
}

noCreatureOnObstacle: GlobalConstraint {
    constraint = ```
        valid = True
        for _, creature in get_all_instances("Creature"):
            association = get_outgoing(creature, "creatureAtTile")
            if association:
                link = association[0]
                target_tile = get_target(link)
                if is_instance(target_tile, "Obstacle"):
                    valid = False
        valid
    ```;
}
"""
