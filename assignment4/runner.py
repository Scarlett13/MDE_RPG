from api.od import ODAPI
from bootstrap.scd import bootstrap_scd
from state.devstate import DevState
from util.loader import parse_and_check

from metamodel import mm_cs
from runtime_mm import runtime_mm
from model import conforming_model
from runtime_model import runtime_model
from simulator import RPGSimulator

from assignment4 import get_actions, termination_condition


def render_text(od: ODAPI):
    # TODO: Implement, so a short description of the current state is printed
    _, world_object = od.get_all_instances("World")[0]
    world_states = od.get_target(od.get_outgoing(world_object, "hasWorldState")[0])
    current_point = od.get_slot_value(world_states, "collected_points")
    world_name = od.get_slot_value(world_object, "name")
    
    _, hero_object = od.get_all_instances("Hero")[0]
    current_hero_tile = od.get_target(od.get_outgoing(hero_object, "creatureAtTile")[0])
    current_hero_level = od.get_source(od.get_incoming(current_hero_tile, "hasTile")[0])
    current_level_name = od.get_slot_value(current_hero_level, "name")
    current_hero_lives = od.get_slot_value(hero_object, "lives")
    
    _, clock = od.get_all_instances("Clock")[0]
    time = od.get_slot_value(clock, "time")
    
    list_monsters =  od.get_all_instances("Monster")
    total_existing_monsters = len(list_monsters)
    
    list_objectives =  od.get_all_instances("Objective")
    total_existing_objectives = len(list_objectives)
    
    txt = (
        "\n=== Simulation State ===\n"
        f"World        : {world_name}\n"
        f"Points       : {current_point}\n"
        f"Level        : {current_level_name}\n"
        f"Lives        : {current_hero_lives}\n"
        f"Time (tick)  : {time}\n"
        f"Monsters     : {total_existing_monsters}\n"
        f"Objectives   : {total_existing_objectives}\n"
    )
    return txt


state = DevState()
scd_mm = bootstrap_scd(state)

# Static Models

rpg_mm = parse_and_check(state, mm_cs, scd_mm, "MM for RPG")
rpg_m = parse_and_check(state, conforming_model, rpg_mm, "Model for RPG")
# Runtime Models
combined_model = conforming_model + "\n\n" + runtime_model
combined_mm = mm_cs + "\n\n" + runtime_mm
rt_rpg_mm = parse_and_check(state, combined_mm, scd_mm, "Runtime MM for RPG")
rt_rpg_m = parse_and_check(state, combined_model, rt_rpg_mm, "Runtime Model for RPG")

sim = RPGSimulator(
    action_generator=get_actions,
    termination_condition=termination_condition,
    renderer=render_text
)

rpg_od = ODAPI(state, rt_rpg_m, rt_rpg_mm)
sim.run(rpg_od)
