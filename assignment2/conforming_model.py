conforming_model = """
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
    
    door1:Door
    door2:Door
    
    obstacle1:Obstacle
    
    trap1:Trap
    
    hero1:Hero {
        lives = 2;
    }
    
    monster1:Monster {
        lives = 1
    }
    
    key1:Key
    key2:Key
    
    objective1:Objective {
        points = 50;
    }
    objective2:Objective {
        points = 50;
    }
    
    ## ------------- BEGIN ASSOCIATIONS -------------
    
    ### world1
    :hasLevel (world1 -> level1)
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
    :creatureAtTile (hero1 -> standardTile1)
    
    ### key1
    :itemAtTile (key1 -> standardTile2)
    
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
    :hasKey (door2 -> key2)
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
    :itemAtTile (objective2 -> standardTile4)
    
    ### key2
    :itemAtTile (key2 -> standardTile5)
    
    ## monster1
    :creatureAtTile (monster1 -> standardTile6)
    ## ------------- END LEVEL2 -------------
    
    
    ## ------------- BEGIN ASSOCIATIONS -------------
"""
