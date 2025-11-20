conforming_model = """
    world1:World {
        name = "My Test World";
    }
    
    level1:Level {
        name = "Level1";
    }
           
    standardTile1:StandardTile
    standardTile2:StandardTile
    
    obstacle1:Obstacle
    
    hero1:Hero {
        lives = 3;
    }
    
    ## ------------- BEGIN ASSOCIATIONS -------------
    
    ### world1
    :hasLevel (world1 -> level1)
    
    ## ------------- BEGIN LEVEL1 -------------
    :hasTile (level1 -> standardTile1)
    :hasTile (level1 -> standardTile2)
    :hasTile (level1 -> obstacle1)
    
     ### standardTile1
    :atLeft (standardTile1 -> obstacle1)
    :atTop (standardTile1 -> standardTile2)
    
    ### obstacle1
    :atRight (obstacle1 -> standardTile1)
    
    ### standardTile2
    :atBottom (standardTile2 -> standardTile1)
    
    ### hero1
    :characterAtTile (hero1 -> obstacle1)
    
    ## ------------- END LEVEL1 -------------
"""
