mm_cs = """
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