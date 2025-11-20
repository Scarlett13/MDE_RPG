import random
from functools import partial
from api.od import ODAPI
from transformation.cloner import clone_od


def precondition_creature_alive(od: ODAPI, creature: str):
    # Example for a pre-condition
    return od.get_slot_value(od.get(creature), "lives") > 0


def precondition_can_use_door(od: ODAPI, door: str):
    # TBD: Check whether the door can be used by the Hero: Do they have the matching Key?
    # raise NotImplementedError
    door_tile = od.get(door)
    
    _, hero = od.get_all_instances("Hero")[0]
    if not hero:
        return False
    
    hero_tile = od.get_target(od.get_outgoing(hero, "creatureAtTile")[0])
    if not hero_tile:
        return False
    
    is_same_tile = hero_tile == door_tile
    if not is_same_tile:
        return False
    
    hero_key_associations = od.get_outgoing(hero, "heroHasItem")
    if not hero_key_associations:
        return False
    
    hero_has_the_key = False
    for key_association in hero_key_associations:
        door_association_list = od.get_outgoing(door_tile, "hasKey")
        if not door_association_list:
            continue
        
        door_association_link = door_association_list[0]

        if door_association_link:
            door_key = od.get_target(door_association_link)
            hero_key = od.get_target(key_association)
            ##assumes door always have key
            is_key_same = od.get_name(door_key) == od.get_name(hero_key)
            if is_key_same:
                hero_has_the_key = True

    return hero_has_the_key



def precondition_creature_can_move(od: ODAPI, target_tile: str):
    # TBD: Check whether the target_tile can be occupied by a creature, i.e. it's not an Obstacle
    
    tile = od.get(target_tile)
    val = od.is_instance(tile, "Obstacle")
    
    return not val


def precondition_fight_possible(od: ODAPI):
    # TBD: Check whether two creatures are on the same Tile so fighting is possible in the current state
    _, hero_object = od.get_all_instances("Hero")[0]
    hero_tile = od.get_name(od.get_target(od.get_outgoing(hero_object, "creatureAtTile")[0]))
    # print(f"should fight hero tile: {hero_tile}")
    monsters = od.get_all_instances("Monster")
    # print(f"should fight monsters: {monsters}")
    for _, monster in monsters:
        monster_tile = od.get_name(od.get_target(od.get_outgoing(monster,"creatureAtTile")[0]))
        # print(f"should fight monster_tile: {monster_tile}")
        if hero_tile == monster_tile:
            return True
    
    return False


def mark_as_moved(od: ODAPI, creature_name: str):
    # TBD: Implement the Helper function to mark the creature as moved
    # raise NotImplementedError
    creature = od.get(creature_name)
    creature_state = od.get_target(od.get_outgoing(creature, "hasCreatureState")[0])
    ##assumes every creature has its own state
    moved = od.get_slot_value(creature_state, "moved")
    new_moved = True
    od.set_slot_value(creature_state, "moved", new_moved)


def action_use_door(od: ODAPI, door: str):
    # TBD: Move the Hero to the connected Door
    _, hero_object = od.get_all_instances("Hero")[0]
    hero_tile = od.get_outgoing(hero_object, "creatureAtTile")[0]
    door_obj = od.get(door)
    connected_door = od.get_target(od.get_outgoing(door_obj, "connectedTo")[0])
    od.delete(hero_tile)
    od.create_link("connected_door_link", "creatureAtTile", hero_object, connected_door)
    
    return [f"Hero used door: {door}"]


def action_move_monster(od: ODAPI, monster: str, target_tile: str):
    # TBD: Move the monster to the target_tile
    # raise NotImplementedError
    is_monster_alive = precondition_creature_alive(od, monster)
    can_monster_move = precondition_creature_can_move(od, target_tile)
    if not is_monster_alive and can_monster_move:
        return [f"{monster} cant move to {target_tile}"]
    
    monster_obj = od.get(monster)
    target_tile_obj = od.get(target_tile)

    current_tile = od.get_outgoing(monster_obj, "creatureAtTile")[0]
    ##assumes monster always on a tile
    od.delete(current_tile)
    od.create_link(None, "creatureAtTile", monster_obj, target_tile_obj)

    return [f"{monster} moved to {target_tile}"]

def action_move_hero(od: ODAPI, target_tile_name: str):
    # TBD: Handle a move of the Hero, incl. all side effects when stepping on special Tiles
    # raise NotImplementedError
    _, hero_object = od.get_all_instances("Hero")[0]
    is_hero_alive = precondition_creature_alive(od, od.get_name(hero_object))
    can_hero_move = precondition_creature_can_move(od, target_tile_name)
    if not is_hero_alive or not can_hero_move:
        return ["Hero cant move to {target_tile_name}"]
    
    target_tile_obj = od.get(target_tile_name)

    current_tile = od.get_outgoing(hero_object, "creatureAtTile")[0]
    ##assumes hero always on a tile
    od.delete(current_tile)
    od.create_link(None, "creatureAtTile", hero_object, target_tile_obj)
    
    ##check if hero can take item
    item_tile_association_list = od.get_incoming(target_tile_obj, "itemAtTile")
    if item_tile_association_list:
        item_tile_association_link = item_tile_association_list[0]
        
        if item_tile_association_link:
            item_at_tile = od.get_source(item_tile_association_link)
            
            if item_at_tile: 
                is_item_objective = od.is_instance(item_at_tile, "Objective")
                od.create_link(None, "heroHasItem", hero_object, item_at_tile)
                
                od.delete(item_tile_association_link)
            
                if is_item_objective:
                    item_points = od.get_slot_value(item_at_tile, "points")
                    _, world_state = od.get_all_instances("WorldState")[0]
                    current_points = od.get_slot_value(world_state, "collected_points")
                    new_points = current_points + item_points
                    od.set_slot_value(world_state, "collected_points", new_points)

            

    if od.is_instance(target_tile_obj,"Trap"):
        hero_lives = od.get_slot_value(hero_object, "lives")
        od.set_slot_value(hero_object, "lives", hero_lives - 1 )
    
    return [f"Hero moved to {target_tile_name}"]


def action_fight(od: ODAPI, hero_name: str, monster_name: str):
    # TBD: Determine the winner of the fight and adjust lives accordingly
    ##get ero instance
    ##get monster instance
    ##get hero live
    ##get monster live
    ##if hero live>=monster live, monster 
    # raise NotImplementedError
    _, hero_obj = od.get_all_instances("Hero")[0]
    monster_obj = od.get(monster_name)

    hero_lives = od.get_slot_value(hero_obj, "lives")
    monster_lives = od.get_slot_value(monster_obj, "lives")
    new_hero_lives = hero_lives
    new_monster_lives = monster_lives

    if hero_lives > monster_lives:
        new_monster_lives = monster_lives - 1
    elif monster_lives > hero_lives:
        new_hero_lives = hero_lives - 1
    else:
        new_hero_lives = hero_lives - 1
        new_monster_lives = monster_lives - 1
    
    od.set_slot_value(monster_obj, "lives", new_monster_lives)
    od.set_slot_value(hero_obj, "lives", new_hero_lives)

    return [f"{hero_name} and {monster_name} are fighting"]


def action_advance_time(od: ODAPI):
    # Example for an action: This advances the time and resets all creatures
    _, clock = od.get_all_instances("Clock")[0]
    time = od.get_slot_value(clock, "time")
    new_time = time + 1
    od.set_slot_value(clock, "time", new_time)
    for _, creature_state in od.get_all_instances("CreatureState"):
        od.set_slot_value(creature_state, "moved", False)

    return [f"Time updated to {new_time}"]


def get_actions(od: ODAPI):
    """
        Retrieve the actions that are possible in the current state
    """
    # Dictionary mapping "Action text" to the (partial) function that is executed
    actions = {}

    # TODO: Determine the currently possible actions and add them to the actions dictionary

    ##check if hero moved
    ##check if hero can move
    ##if hero moved to a monster, fight
    ##if hero moved to an item, take
    ##if hero already moved, and there is a monster at the level, do
        ##check if monster can move
        ##move
        ##if a monster move to a hero, fight
    ##

    _, hero_object = od.get_all_instances("Hero")[0]
    hero_tile_link = od.get_outgoing(hero_object, "creatureAtTile")[0]
    is_hero_alive = precondition_creature_alive(od, od.get_name(hero_object))
    current_hero_tile = od.get_target(hero_tile_link)
    hero_states = od.get_target(od.get_outgoing(hero_object, "hasCreatureState")[0])
    is_hero_moved = od.get_slot_value(hero_states, "moved")
    current_hero_level = od.get_source(od.get_incoming(current_hero_tile, "hasTile")[0])
    
    if is_hero_alive and not is_hero_moved:
        for assoc_name in ("atTop", "atBottom", "atLeft", "atRight"):
            target_list = od.get_outgoing(current_hero_tile, assoc_name)
            target_link = False
            if target_list:
                target_link = target_list[0]

            if not target_link:
                continue
            
            target_tile = od.get_target(target_link)
            if not target_tile:
                continue
                
            hero_can_move = precondition_creature_can_move(od, od.get_name(target_tile))
            if hero_can_move:
                actions[f"Hero moving to {od.get_name(target_tile)}..."] = partial(action_move_hero, target_tile_name=od.get_name(target_tile))
                #action_move_hero(od, od.get_name(target_tile))
                mark_as_moved(od, od.get_name(hero_object))

    monsters = od.get_all_instances("Monster")
    for _, monster_object in monsters:
        is_monster_alive = precondition_creature_alive(od, od.get_name(monster_object))
        current_monster_state_asociation = od.get_outgoing(monster_object, "hasCreatureState")[0]
        current_monster_state = od.get_target(current_monster_state_asociation)
        current_monster_tile_asociation = od.get_outgoing(monster_object, "creatureAtTile")[0]
        current_monster_tile = od.get_target(current_monster_tile_asociation)
        monster_states = od.get_target(od.get_outgoing(monster_object, "hasCreatureState")[0])
        is_monster_moved = od.get_slot_value(monster_states, "moved")
        monster_name = od.get_name(monster_object)
        valid_neighbor_tiles = []
        selected_neighbor_tile = None
        monster_level_association = od.get_outgoing(monster_object, "monsterAtLevel")[0]
        monster_level = od.get_target(monster_level_association)
        
        if is_monster_alive and not is_monster_moved:
            for assoc_name in ("atTop", "atBottom", "atLeft", "atRight"):
                target_list = od.get_outgoing(current_monster_tile, assoc_name)
                if target_list:
                    target_link = target_list[0]

                    if not target_link:
                        continue
                    
                    target_tile = od.get_target(target_link)
                    if not target_tile:
                        continue
                        
                    monster_can_move = precondition_creature_can_move(od, od.get_name(target_tile))
                    if monster_can_move:
                        valid_neighbor_tiles.append(target_tile)
        
        elif not is_monster_alive:
            od.delete(monster_level_association)
            od.delete(current_monster_tile_asociation)
            od.delete(current_monster_state_asociation)
            od.delete(current_monster_state)
            od.delete(monster_object)
            
            continue
        
        if valid_neighbor_tiles:
            selected_neighbor_tile = random.choice(valid_neighbor_tiles)
        
        # print(f"valid tiles: {valid_neighbor_tiles}")
        # print(f"monster level: {monster_level}")
        # print(f"current monster tile: {od.get_name(current_monster_tile)}")
        # print(f"current hero level: {current_hero_level}")
        # print(f"current hero tile name: {od.get_name(current_hero_tile)}")
        
        if selected_neighbor_tile and monster_level == current_hero_level and is_hero_moved:
            actions[f"{monster_name} moving to random tile: {od.get_name(selected_neighbor_tile)}..."] = partial(action_move_monster, monster= monster_name, target_tile = od.get_name(selected_neighbor_tile))
            # action_move_monster(od, monster_name, od.get_name(target_tile))
            mark_as_moved(od, od.get_name(monster_object))                

        ##check if the hero and monster should fight
        should_fight = precondition_fight_possible(od)
        
        # list_creature_at_tiles = od.get_incoming(current_hero_tile, "creatureAtTile")
        
        # for creature in list_creature_at_tiles:
        if should_fight:
            actions[f"Hero is fighting with {od.get_name(monster_object)}..."] = partial(action_fight, hero_name = od.get_name(hero_object), monster_name=od.get_name(monster_object))
            #action_fight(od, od.get_name(hero_object), od.get_name(creature))

    all_doors = od.get_all_instances("Door")
    for _, door in all_doors:
        if precondition_can_use_door(od, od.get_name(door)):
            actions[f"Using door {od.get_name(door)}..."] = partial(action_use_door, door = od.get_name(door))

    # If no other action is possible, add the (one and only) choice to advance time
    if len(actions) == 0:
        actions["Continue..."] = action_advance_time

    return make_actions_pure(actions.items(), od)


def make_actions_pure(actions, od):
    """
        Adjust the actions so they are executed on a cloned OD
    """
    # Copy model before modifying it
    def exec_pure(action_to_exec, original_od):
        cloned_rt_m = clone_od(original_od.state, original_od.m, original_od.mm)
        new_od = ODAPI(original_od.state, cloned_rt_m, original_od.mm)
        msgs = action_to_exec(new_od)
        return new_od, msgs

    for descr, action in actions:
        yield descr, partial(exec_pure, action, od)


def termination_condition(od: ODAPI):
    # TBD: implement the termination conditions, returning None means no termination condition is satisfied
    # Otherwise, return a string with the reason for termination
    _, hero_obj = od.get_all_instances("Hero")[0]
    hero_lives = od.get_slot_value(hero_obj, "lives")
    
    if hero_lives <= 0:
        return "Hero lost all their lives"

    still_have_objectives = False

    objectives = od.get_all_instances("Objective")
    for _, objective in objectives:
        if od.get_outgoing(objective, "itemAtTile"):
            still_have_objectives = True
            break

    if not still_have_objectives:
        return "All objectives are collected"

    return None
