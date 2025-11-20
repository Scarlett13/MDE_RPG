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
    
    # #attribute named "width" of type Integer for class Level (in Tiles)
    # Level_width:AttributeLink (Level -> Integer) {
    #     name = "width";
    #     optional = False;
    # }
    
    # #attribute named "height" of type Integer for class Level (in Tiles)
    # Level_height: AttributeLink (Levels -> Integer) {
    #     name = "height";
    #     optional = False;
    # }
    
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
    
    # #attribute named "xpos" of type Integer for class Tiles
    # Tile_xpos:AttributeLink (Tile -> Integer) {
    #     name = "xpos";
    #     optional = False;
    # }
    
    # #attribute named "ypos" of type String for class Tiles
    # Tile_ypos:AttributeLink (Tile -> String) {
    #     name = "ypos";
    #     optional = False;
    # }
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
    
    ## ------------- BEGIN CHARACTERS -------------
    # Character:Class{
    #     abstract = True;
        
    #     #constraints for character class
    #     constraint = ```
    #         # strength cant go below 0
    #         get_value(get_slot(this, "strength")) > 0
    #     ```;
    # }
    
    # #attribute named "strength" of type Integer for class Character
    # Character_strength: AttributeLink (Character -> Integer) {
    #     name = "strength";
    #     optional = False;
    # }
    ## ------------- END CHARACTERS -------------
        
    ## ------------- BEGIN HERO -------------
    Hero:Class{
        abstract = False;
        #only 1 hero can exists at one time
        lower_cardinality = 1;
        upper_cardinality = 1;
        constraint = ```
            get_slot_value(this, "lives") > 0
        ```;
    }
    
    Hero_lives: AttributeLink (Hero -> Integer) {
        name = "lives";
        optional = False;
    }
    
    
    ## ------------- END HERO -------------
    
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
    
    heroAtTile: Association (Hero -> StandardTile) {
        source_upper_cardinality = 1;
        target_lower_cardinality = 1;
        target_upper_cardinality = 1;
    }
    
    itemAtTile: Association (Item -> StandardTile) {
        source_upper_cardinality = 1;
        target_lower_cardinality = 1;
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
        target_lower_cardinality = 1;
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

conforming_model = """
    world1:World {
        name = "MyWorld";
    }
    
    level1:Level {
        name = "Level1";
    }
    level2:Level {
        name = "Level2";
    }
    level3:Level {
        name = "Level3";
    }
    
           
    standardTile1:StandardTile
    standardTile2:StandardTile
    standardTile3:StandardTile
    standardTile4:StandardTile
    standardTile5:StandardTile
    
    door1:Door
    door2:Door
    door3:Door
    
    obstacle1:Obstacle
    
    trap1:Trap
    
    hero1:Hero {
        lives = 3;
    }
    
    key1:Key
    key2:Key
    
    objective1:Objective {
        points = 55;
    }
    objective2:Objective {
        points = 45;
    }
    
    ## ------------- BEGIN ASSOCIATIONS -------------
    
    ### world1
    :hasLevel (world1 -> level1)
    :hasLevel (world1 -> level2)
    :hasLevel (world1 -> level2)

    
    ## ------------- BEGIN LEVEL1 -------------
    :hasTile (level1 -> standardTile1)
    :hasTile (level1 -> standardTile2)
    :hasTile (level1 -> door1)
    :hasTile (level1 -> trap1)
    
     ### standardTile1
    :atLeft (standardTile1 -> trap1)
    :atTop (standardTile1 -> standardTile2)
    
    ### trap1
    :atRight (trap1 -> standardTile1)
    :atTop (trap1 -> door1)
    
    ### standardTile2
    :atBottom (standardTile2 -> standardTile1)
    :atLeft (standardTile2 -> door1)
    
    ### door1
    :atBottom (door1 -> trap1)
    :atRight (door1 -> standardTile2)
    :hasKey (door1 -> key1)
    :connectedTo (door1 -> door2)
    
    ### hero1
    :heroAtTile (hero1 -> standardTile1)
    
    ### key1
    :itemAtTile (key1 -> standardTile2)
    
    ## ------------- END LEVEL1 -------------
    
    ## ------------- BEGIN LEVEL2 -------------
    ### level2
    :hasTile (level2 -> standardTile3)
    :hasTile (level2 -> standardTile4)
    :hasTile (level2 -> standardTile5)
    :hasTile (level2 -> door2)
    :hasTile (level2 -> obstacle1)
    
    ### door2
    :atLeft (door2 -> obstacle1)
    :atTop (door2 -> standardTile3)
    :hasKey (door2 -> key2)
    :connectedTo (door2 -> door3)
    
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
    
    ### standardTile5
    :atRight (standardTile5 -> obstacle1)
    
    ### objective1
    :itemAtTile (objective1 -> standardTile3)
    
    ### objective2
    :itemAtTile (objective2 -> standardTile4)
    
    ### key2
    :itemAtTile (key2 -> standardTile5)
    ## ------------- END LEVEL2 -------------
    
    ## ------------- BEGIN LEVEL3 -------------
    
    :hasTile (level3 -> door3)
    ### door3
    :connectedTo (door3 -> door1)
    
    ## ------------- END LEVEL3 -------------
    
    
    ## ------------- BEGIN ASSOCIATIONS -------------

"""

from state.devstate import DevState
from bootstrap.scd import bootstrap_scd
from concrete_syntax.textual_od import parser
from framework.conformance import Conformance, render_conformance_check_result
from concrete_syntax.plantuml import renderer as plantuml
from concrete_syntax.plantuml.make_url import make_url

state = DevState()
print("Load SCD")
mmm = bootstrap_scd(state)
print("Done")

print("Parsing MM")
mm = parser.parse_od(state, m_text=mm_cs, mm=mmm)
print("Done")

print("Parsing Conforming Model")
cm = parser.parse_od(state, m_text=conforming_model, mm=mm)
print("Done")

print("Valid?")
conf = Conformance(state, cm, mm)
print(render_conformance_check_result(conf.check_nominal()))