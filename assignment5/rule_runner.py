from api.od import ODAPI
from bootstrap.scd import bootstrap_scd
from state.devstate import DevState
from util.loader import parse_and_check, load_rules
from models import mm_rpg_def, m_rpg_def, rt_mm_rpg_def, rt_m_rpg_def
from simulator import RPGSimulator
from assignment5 import get_rules, TerminationCondition


def render_text(od: ODAPI):
    # TODO: put your rendering function here
    _, world_object = od.get_all_instances("World")[0]
    world_states = od.get_target(od.get_outgoing(world_object, "hasWorldState")[0])
    current_point = od.get_slot_value(world_states, "collected")
    world_name = od.get_slot_value(world_object, "name")

    _, hero_object = od.get_all_instances("Hero")[0]
    current_hero_tile = od.get_target(od.get_outgoing(hero_object, "creatureAtTile")[0])
    current_hero_level = od.get_source(od.get_incoming(current_hero_tile, "hasTile")[0])
    current_level_name = od.get_slot_value(current_hero_level, "name")
    current_hero_lives = od.get_slot_value(hero_object, "lives")
    current_hero_objectives = len([obj for obj in od.get_outgoing(hero_object, "heroHasItem") if
                                   od.is_instance(od.get_target(obj),"Objective")])

    _, clock = od.get_all_instances("Clock")[0]
    time = od.get_slot_value(clock, "time")

    list_monsters = od.get_all_instances("Monster")
    dead_monsters = len([mons for mons in od.get_all_instances("Monster") if od.get_slot_value(od.get(mons[0]),"lives") <= 0])
    total_existing_monsters = len(list_monsters) - dead_monsters


    list_objectives = od.get_all_instances("Objective")
    total_existing_objectives = len(list_objectives) - current_hero_objectives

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
rpg_mm = parse_and_check(state, mm_rpg_def, scd_mm, "MM for RPG")
rpg_m = parse_and_check(state, m_rpg_def, rpg_mm, "Model for RPG")
# Runtime Models
rt_rpg_mm = parse_and_check(state, rt_mm_rpg_def, scd_mm, "Runtime MM for RPG")
rt_rpg_m = parse_and_check(state, rt_m_rpg_def, rt_rpg_mm, "Runtime Model for RPG")

rule_generator = get_rules(state, rt_rpg_mm)
rule_sim = RPGSimulator(
    action_generator=rule_generator,
    termination_condition=TerminationCondition(state, rt_rpg_mm),
    renderer=render_text
)

rpg_od = ODAPI(state, rt_rpg_m, rt_rpg_mm)
rule_sim.run(rpg_od)