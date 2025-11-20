# TODO: add your meta-model
mm_rpg_def = """
    ## ------------- BEGIN WORLD -------------
    World:Class{
        lower_cardinality = 1;
        upper_cardinality = 1;
        abstract = False;
    }
    
    #attribute named "name" of type String for class World
    World_name: AttributeLink (World -> String) {
        name = "name";
        optional = False;
    }
    ## ------------- END WORLD -------------
    
    ## ------------- BEGIN LEVELS -------------
    Level:Class{
        lower_cardinality = 1;
        abstract = False;
    }
    
    #attribute named "name" of type String for class Level
    Level_name: AttributeLink (Level -> String) {
        name = "name";
        optional = False;
    }
    ## ------------- BEGIN LEVELS -------------
    
    ## ------------- BEGIN TILES -------------
    Tile: Class{
        lower_cardinality = 1;
        abstract = True;
    }
    ## ------------- END TILES -------------
    
    ## ------------- BEGIN STANDARDTILES -------------
    StandardTile:Class
    :Inheritance (StandardTile -> Tile)
    ## ------------- END STANDARDTILES -------------
    
    ## ------------- BEGIN TRAPS -------------
    Trap: Class
    :Inheritance (Trap -> Tile)
    ## ------------- END Trap -------------
    
    ## ------------- BEGIN OBSTACLES -------------
    Obstacle: Class
    :Inheritance (Obstacle -> Tile)
    ## ------------- END OBSTACLES -------------
    
    ## ------------- BEGIN DOORS -------------
    Door: Class
    :Inheritance (Door -> Tile)
    ## ------------- END Doors -------------
    
    ## ------------- BEGIN CREATURE -------------
    Creature:Class{
        abstract = True;
    }
    ## ------------- END CREATURE -------------
    
    ## ------------- BEGIN HERO -------------
    Hero:Class{
        abstract = False;
        #only 1 hero can exists at one time
        lower_cardinality = 1;
        upper_cardinality = 1;
        constraint = ```
            get_slot_value(this, "lives") >= 0
        ```;
    }
    
    Hero_lives: AttributeLink (Hero -> Integer) {
        name = "lives";
        optional = False;
    }
    :Inheritance (Hero -> Creature)
    ## ------------- END HERO -------------
    
    ## ------------- BEGIN MONSTER -------------
    Monster:Class{
        abstract = False;
        constraint = ```
            get_slot_value(this, "lives") >= 0
        ```;
    }
    
    Monster_lives: AttributeLink (Monster -> Integer) {
        name = "lives";
        optional = False;
    }
    :Inheritance (Monster -> Creature)
    ## ------------- END MONSTER -------------
    
    ## ------------- BEGIN ITEMS -------------
    Item: Class{
        abstract = True;
    }
    ## ------------- END ITEMS -------------
    
    ## ------------- BEGIN OBJECTIVES -------------
    Objective: Class{
        abstract = False;
        
        #constraints for objective class
        constraint = ```
            # points cant go below 0
            get_value(get_slot(this, "points")) > 0 and get_value(get_slot(this, "points")) <= 100
        ```;
    }
    :Inheritance (Objective -> Item)
    
    #attribute named "points" of type Integer for class Objective
    Objective_points: AttributeLink (Objective -> Integer) {
        name = "points";
        optional = False;
    }
    ## ------------- END OBJECTIVES -------------
    
    ## ------------- BEGIN KEYS -------------
    Key:Class {
        abstract = False;
    }
    :Inheritance (Key -> Item)
    ## ------------- END KEYS -------------
    
    ## ------------- BEGIN ASSOCIATIONS -------------
    
    atTop: Association (Tile -> Tile) {
        target_upper_cardinality = 1;
        source_upper_cardinality = 1;
        
        constraint = ```
            valid_association = False
            valid_target = False
        
            source_tile = get_source(this)
            target_tile = get_target(this)
            
            association = get_outgoing(target_tile, "atBottom")
            
            if association:
                test_association = association[0]
                association_target = get_target(test_association)
                valid_target = (association_target == source_tile) 
                valid_association = True
            
            valid_target and valid_association     
        ```;
    }
    
    atBottom: Association (Tile -> Tile) {
        target_upper_cardinality = 1;
        source_upper_cardinality = 1;
        
        constraint = ```
            valid_association = False
            valid_target = False
            
            source_tile = get_source(this)
            target_tile = get_target(this)
            
            association = get_outgoing(target_tile, "atTop")
            
            if association:
                test_association = association[0]
                association_target = get_target(test_association)
                valid_target = (association_target == source_tile) 
                valid_association = True
            
            valid_target and valid_association     
        ```;
    }
    
    atLeft: Association (Tile -> Tile) {
        target_upper_cardinality = 1;
        source_upper_cardinality = 1;
        
        constraint = ```
            valid_association = False
            valid_target = False
            
            source_tile = get_source(this)
            target_tile = get_target(this)
            
            association = get_outgoing(target_tile, "atRight")
            
            if association:
                test_association = association[0]
                association_target = get_target(test_association)
                valid_target = (association_target == source_tile) 
                valid_association = True
            
            valid_target and valid_association     
        ```;
    }
    
    atRight: Association (Tile -> Tile) {
        target_upper_cardinality = 1;
        source_upper_cardinality = 1;
        
        constraint = ```
            valid_association = False
            valid_target = False
            
            source_tile = get_source(this)
            target_tile = get_target(this)
            
            association = get_outgoing(target_tile, "atLeft")
            
            if association:
                test_association = association[0]
                association_target = get_target(test_association)
                valid_target = (association_target == source_tile) 
                valid_association = True
            
            valid_target and valid_association     
        ```;
    }
    
    hasTile: Association (Level -> Tile) {
        source_upper_cardinality = 1;
        source_lower_cardinality = 1;
        target_lower_cardinality = 1;
    }
    
    creatureAtTile: Association (Creature -> Tile) {
        source_upper_cardinality = 2;
        target_lower_cardinality = 1;
        target_upper_cardinality = 1;
    }

    monsterAtLevel: Association (Monster -> Level) {
        source_upper_cardinality = 1;
        target_upper_cardinality = 1;
        target_lower_cardinality = 1;

        constraint = ```
            monster = get_source(this)
            level = get_target(this)
            tiles = get_incoming(level, "hasTile")
            monster_counter = 0
            for obj in tiles:
                tile = get_target(obj)
                creature_ass = get_incoming(tile, "creatureAtTile")
                if creature_ass:
                    type_name = get_type_name(get_source(creature_ass))
                    if type_name == "Monster":
                        monster_counter += 1
            
            monster_counter <= 1
        ```;
    }
    
    itemAtTile: Association (Item -> Tile) {
        source_upper_cardinality = 1;
        target_lower_cardinality = 0;
        target_upper_cardinality = 1;
    }
    
    hasLevel: Association (World -> Level){
        source_upper_cardinality = 1;
        source_lower_cardinality = 1;
        target_lower_cardinality = 1;
    }
    
    hasKey: Association (Door -> Key) {
        source_upper_cardinality = 1;
        source_lower_cardinality = 1;
        target_upper_cardinality = 1;
        target_lower_cardinality = 0;
    }
    
    connectedTo: Association (Door -> Door) {
        source_upper_cardinality = 1;
        source_lower_cardinality = 1;
        target_lower_cardinality = 1;
        target_upper_cardinality = 1;
        
        constraint = ```
            valid_target = False
            valid_level = False
            
            source = get_source(this)
            target = get_target(this)
            
            association = get_outgoing(target, "connectedTo")
            
            if association:
                test_association = association[0]
                association_target = get_target(test_association)
                valid_target = (association_target == source)
                source_level = get_source(get_incoming(source, "hasTile")[0])
                target_level = get_source(get_incoming(target, "hasTile")[0])
                valid_level =  source_level != target_level
                
            valid_level and valid_target
        ```;
    }
    
    totalPoints: GlobalConstraint {
        constraint = ```
            total_points = 0
            for _, objective_id in get_all_instances("Objective"):
                total_points += get_slot_value(objective_id, "points")
                
            total_points <= 100
        ```;
    }
    
    ## ------------- END ASSOCIATIONS -------------

"""

# TODO: add your runtime-meta-model
rt_mm_rpg_def = mm_rpg_def + """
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
        get_slot_value(this, "collected") >= 0
    ```;
}
WorldState_collected: AttributeLink (WorldState -> Integer) {
    name = "collected";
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

CreatureState_damaged: AttributeLink (CreatureState -> Boolean) {
    name = "damaged";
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


# TODO: add a valid instance of your meta-model
m_rpg_def = """
    world1:World {
        name = "My Conforming World";
    }
    
    level1:Level {
        name = "Level1";
    }
    
    level2:Level {
        name = "Level2";
    }
           
    standardTile1:StandardTile
    standardTile2:StandardTile
    standardTile3:StandardTile
    standardTile4:StandardTile
    standardTile5:StandardTile
    standardTile6:StandardTile
    standardTileA:StandardTile
    standardTileB:StandardTile

    door1:Door
    door2:Door
    
    obstacle1:Obstacle
    
    trap1:Trap
    
    hero1:Hero {
        lives = 2;
    }
    
    monster1:Monster {
        lives = 1;
    }
    
    monster2:Monster {
        lives = 1;
    }
    
    key1:Key
    
    objective1:Objective {
        points = 50;
    }
    
    #objective2:Objective {
    #   points = 50;
    #}

    ## ------------- BEGIN ASSOCIATIONS -------------
    
    ### world1
    :hasLevel (world1 -> level1)
    :hasLevel (world1 -> level2)
    
    ## ------------- BEGIN LEVEL1 -------------
    :hasTile (level1 -> standardTile1)
    :hasTile (level1 -> standardTile2)
    :hasTile (level1 -> standardTileA)
    :hasTile (level1 -> standardTileB)
    :hasTile (level1 -> trap1)
    :hasTile (level1 -> door1)
    
     ### standardTile1
    :atLeft (standardTile1 -> trap1)
    :atTop (standardTile1 -> standardTile2)
    
    ### standardTileA
    :atTop (standardTileA -> standardTileB)
    :atBottom (standardTileA -> standardTile2)
    
    ### standardTileB
    :atBottom (standardTileB -> standardTileA)
        
    ### trap1
    :atRight (trap1 -> standardTile1)
    :atTop (trap1 -> door1)
    
    ### standardTile2
    :atBottom (standardTile2 -> standardTile1)
    :atLeft (standardTile2 -> door1)
    :atTop (standardTile2 -> standardTileA)
    
    ### door1
    :atBottom (door1 -> trap1)
    :atRight (door1 -> standardTile2)
    :hasKey (door1 -> key1)
    :connectedTo (door1 -> door2)
    
    ### hero1
    :creatureAtTile (hero1 -> standardTile1)
    
    ### key1
    :itemAtTile (key1 -> standardTile2)
    
    ## monster2
    :creatureAtTile (monster2 -> standardTileB)
    :monsterAtLevel (monster2 -> level1)
    
    ## ------------- END LEVEL1 -------------
    
    ## ------------- BEGIN LEVEL2 -------------
    ### level2
    :hasTile (level2 -> standardTile3)
    :hasTile (level2 -> standardTile4)
    :hasTile (level2 -> standardTile5)
    :hasTile (level2 -> standardTile6)
    :hasTile (level2 -> door2)
    :hasTile (level2 -> obstacle1)
    
    ### door2
    :atLeft (door2 -> obstacle1)
    :atTop (door2 -> standardTile3)
    :connectedTo (door2 -> door1)
    
    ### obstacle1
    :atRight (obstacle1 -> door2)
    :atTop (obstacle1 -> standardTile4)
    :atLeft (obstacle1 -> standardTile5)
    
    ### standardTile3
    :atBottom (standardTile3 -> door2)
    :atLeft (standardTile3 -> standardTile4)
    
    ### standardTile4
    :atBottom (standardTile4 -> obstacle1)
    :atRight (standardTile4 -> standardTile3)
    :atLeft (standardTile4 -> standardTile6)
    
    ### standardTile5
    :atRight (standardTile5 -> obstacle1)
    :atTop (standardTile5 -> standardTile6)
    
    ### standardTile6
    :atBottom (standardTile6 -> standardTile5)
    :atRight (standardTile6 -> standardTile4)
    
    ### objective1
    :itemAtTile (objective1 -> standardTile3)
    
    ### objective2
    #:itemAtTile (objective2 -> standardTileA)
    
    ## monster1
    :creatureAtTile (monster1 -> standardTile5)
    :monsterAtLevel (monster1 -> level2)
    ## ------------- END LEVEL2 -------------
    
    
    ## ------------- BEGIN ASSOCIATIONS -------------
"""


# TODO: add a valid instance of the additional runtime-information
rt_m_rpg_def = m_rpg_def + """

clock:Clock {
    time = 0;
}

worldstate:WorldState {
    collected = 0;
}

hero1state:CreatureState {
    moved = False;
    damaged = False;
}

monster1state:CreatureState {
    moved = False;
    damaged = False;
}
monster2state:CreatureState {
    moved = False;
    damaged = False;
}

:hasWorldState (world1 -> worldstate)
:hasCreatureState (hero1 -> hero1state)
:hasCreatureState (monster1 -> monster1state)
:hasCreatureState (monster2 -> monster2state)

"""