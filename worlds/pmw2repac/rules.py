from __future__ import annotations

from typing import TYPE_CHECKING
from collections.abc import Mapping

from BaseClasses import Entrance

from . import data

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, Rule, True_, False_, CanReachLocation, CanReachRegion

if TYPE_CHECKING:
    from .world import PMW2RepacWorld

rule_convert = {
    "bb": Has("Progressive Butt Bounce"),
    "sbb": Has("Progressive Butt Bounce", count=2),
    "fk": Has("Flip Kick"),
    "rr": Has("Rev Roll"),
    "dt": Has("Pac-Dot Attack"),
    "f": Has("Flutter"),
    "dk": Has("Progressive Dolphin Kick"),
    "sdk": Has("Progressive Dolphin Kick", count=2),

    "cs": Has("Cherry Switch"),
    "ss": Has("Strawberry Switch"),
    "os": Has("Orange Switch"),
    "as": Has("Apple Switch"),
    "ms": Has("Melon Switch")
}

hasAllGoldenFruits = HasAll("Golden Cherry", "Golden Strawberry", "Golden Apple", "Golden Orange", "Golden Melon")
hasAllKeys = HasAll("Windy Woods Key", "Thunder Snow Mountain Key", "Fiery Caverns Key", "Dim Underwaters Key", "Ghost Island Key")
hasAllFruitSwitches = HasAll("Cherry Switch", "Strawberry Switch", "Orange Switch", "Apple Switch", "Melon Switch")
canBeatSpooky = (rule_convert["sbb"] & rule_convert["rr"] & rule_convert["fk"]) | (rule_convert["sbb"] & rule_convert["rr"] & rule_convert["dt"])
canBeatTocMan = rule_convert["sbb"] & rule_convert["rr"] & rule_convert["fk"]

def set_all_rules(world: PMW2RepacWorld) -> None:
    set_entrance_rules(world)
    set_specific_entrance_rules(world)
    set_checkpoint_entrance_rules(world)
    set_specific_checkpoint_entrance_rules(world)
    set_location_rules(world)
    set_goal(world)

def set_entrance_rules(world: PMW2RepacWorld) -> None:
    if world.options.level_randomizer:
        for level, levelData in data.level_data.items():
            if world.options.goal_boss == 0 and levelData["id"] > data.level_data["Spooky"]["id"]:
                break

            entrance = world.get_entrance("World Map to " + level)
            world.set_rule(entrance, Has(level))
    else:
        prev_level = ""
        for level, levelData in data.level_data.items():

            if world.options.goal_boss == 0 and levelData["id"] > data.level_data["Spooky"]["id"]:
                break

            item_rule = True_()
            if levelData["id"] > data.level_data["Legendary Story"]["id"]:
                i = 0
            elif levelData["id"] > data.level_data["Pac-Marine Battle!"]["id"]:
                item_rule = Has("Ghost Island Key")
            elif levelData["id"] > data.level_data["Burning-Hot Beats"]["id"]:
                item_rule = Has("Dim Underwaters Key")
            elif levelData["id"] > data.level_data["Boom! Boom! Clap!"]["id"]:
                item_rule = Has("Fiery Caverns Key")
            elif levelData["id"] > data.level_data["Hunter of Darkness"]["id"]:
                item_rule = Has("Thunder Snow Mountain Key")
            elif levelData["id"] > data.level_data["A Long Poisonous Tongue"]["id"]:
                item_rule = Has("Windy Woods Key")
            elif levelData["id"] > data.level_data["Spooky"]["id"]:
                item_rule = hasAllGoldenFruits
            elif levelData["id"] > data.level_data["Whale on a Sub"]["id"]:
                item_rule = Has("Golden Melon")
            elif levelData["id"] > data.level_data["Blinky in the Caldera"]["id"]:
                item_rule = Has("Golden Orange")
            elif levelData["id"] > data.level_data["Pinky's Revenge"]["id"]:
                item_rule = Has("Golden Apple")
            elif levelData["id"] > data.level_data["Inky's Whimsy"]["id"]:
                item_rule = Has("Golden Strawberry")
            elif levelData["id"] > data.level_data["Clyde's Frog"]["id"]:
                item_rule = Has("Golden Cherry")

            entrance = world.get_entrance("World Map to " + level)

            if prev_level != "":
                reg_str = prev_level
                prev_level_checkpoints = len(data.level_data[prev_level]["Checkpoints"].keys())
                if prev_level_checkpoints != 0:
                    reg_str += " Checkpoint " + str(prev_level_checkpoints)
                world.set_rule(entrance, CanReachLocation(prev_level + " - Clear", reg_str) & item_rule)
            else:
                world.set_rule(entrance, item_rule)

            #clear level_clear_rules once certain areas are reached.
            if levelData["id"] % 4 == 0 and levelData["id"] < data.level_data["Spooky"]["id"]:
                prev_level = ""
            elif levelData["id"] == data.level_data["Ghost Bayou"]["id"]:
                prev_level = ""
            elif levelData["id"] % 2 == 0 and levelData["id"] >= data.level_data["A Long Poisonous Tongue"]["id"]:
                prev_level = ""
            else:
                prev_level = level

def set_specific_entrance_rules(world: PMW2RepacWorld) -> None:
    world.set_rule(world.get_entrance("World Map to Spooky"), hasAllGoldenFruits)

    if world.options.level_randomizer:
        world.set_rule(world.get_entrance("World Map to Spooky"), hasAllGoldenFruits & Has("Spooky"))
    else:
        world.set_rule(world.get_entrance("World Map to Spooky"), hasAllGoldenFruits)

    if world.options.goal_boss == 1:
        if world.options.level_randomizer:
            world.set_rule(world.get_entrance("World Map to Legendary Story"), hasAllKeys & Has("Legendary Story"))
            world.set_rule(world.get_entrance("World Map to Flying Dark Shadow"), hasAllGoldenFruits & hasAllKeys & Has("Flying Dark Shadow"))
        else:
            world.set_rule(world.get_entrance("World Map to Legendary Story"), hasAllKeys)
            world.set_rule(world.get_entrance("World Map to Flying Dark Shadow"), hasAllGoldenFruits & hasAllKeys)

def set_checkpoint_entrance_rules(world: PMW2RepacWorld) -> None:
    for level, levelData in data.level_data.items():
        if world.options.goal_boss == 0 and levelData["id"] > data.level_data["Spooky"]["id"]:  # we hate pac-village
            break
        if levelData["id"] == 0:
            continue

        for checkSet, checkData in levelData.items():
            if checkSet == "Checkpoints":
                num_checkpoints = len(checkData.keys())
                for i in range(num_checkpoints):
                    ent_str: str
                    if i == 0:
                        ent_str = level + " to Checkpoint 1"
                    else:
                        ent_str = level + " Checkpoint " + str(i) + " to Checkpoint " + str(i + 1)

                    rule_string = create_rule_string(world, checkData[i + 1].items())

                    rule = create_rule_with_strings(rule_string, ent_str, False)
                    entrance = world.get_entrance(ent_str)

                    # print(ent_str)
                    # print(rule)
                    world.set_rule(entrance, rule)

def set_specific_checkpoint_entrance_rules(world: PMW2RepacWorld) -> None:
    if world.options.logic_difficulty == 2:
        rule = rule_convert["rr"]
        world.set_rule(world.get_entrance("Volcanic Panic Checkpoint 0 to Checkpoint 8"), rule)
        world.set_rule(world.get_entrance("Hot! Fire Trouble Checkpoint 0 to Checkpoint 7"), rule)

def set_location_rules(world: PMW2RepacWorld) -> None:
    level_clear_rules = []
    for level, levelData in data.level_data.items():
        for checkSet, checkData in levelData.items():
            if checkSet == "id" or checkSet == "Checkpoints" or (not world.options.gold_medal_checks and checkSet == "Gold Medal"): continue
            if checkSet == "Clear" or checkSet == "Gold Medal":
                if level == "Pac-Village": continue

                rules_string = create_rule_string(world, levelData[checkSet].items())
                
                try:
                    loc = level + " - " + checkSet
                    location = world.get_location(loc)
                    # print(loc)
                    world.set_rule(location, create_rule_with_strings(rules_string, loc, False))
                except KeyError:
                    pass
            else:
                for check, ruleData in checkData.items():
                    # ik this is duplicated but who cares
                    loc = ""
                    if checkSet == "Collectibles":
                        for collectibleLocation, collectibleData in ruleData.items(): #yes this is hard to understand but ruleData is the dicts for each collectible type here
                            loc = level + " - " + check + " - " + collectibleLocation
                            rules_string = create_rule_string(world, collectibleData.items())
                            try:
                                location = world.get_location(loc)
                                # print(loc)
                                rule = create_rule_with_strings(rules_string, loc, False)
                                world.set_rule(location, rule)
                                #print(rule)
                            except KeyError:
                                pass
                    else:
                        loc = level + " - " + checkSet[:-1] + " - " + check

                    rules_string = create_rule_string(world, ruleData.items())
                    is_all_fruits = check == "Collect All Fruits"

                    try:
                        location = world.get_location(loc)
                        #print(loc)
                        world.set_rule(location, create_rule_with_strings(rules_string, loc, is_all_fruits))
                    except KeyError:
                        pass

def set_goal(world: PMW2RepacWorld) -> None:
    #Change when we have to collect a goal item
    if world.options.goal_boss.value == 0:
        world.set_completion_rule(hasAllGoldenFruits)
        if world.options.level_randomizer:
            world.set_completion_rule(Has("Spooky") & hasAllGoldenFruits & canBeatSpooky)
        else:
            world.set_completion_rule(hasAllGoldenFruits & canBeatSpooky)
    else:
        world.set_completion_rule(hasAllGoldenFruits & hasAllKeys) #use events for this
        if world.options.level_randomizer:
            world.set_completion_rule(HasAll("Spooky", "Flying Dark Shadow") & hasAllGoldenFruits & hasAllKeys & canBeatSpooky & canBeatTocMan)
        else:
            world.set_completion_rule(hasAllGoldenFruits & hasAllKeys & canBeatSpooky & canBeatTocMan)

def create_rule_string(world: PMW2RepacWorld, rule_data: Mapping[str, str]) -> str:
    rules_string = ""
    for rulesType, rules in rule_data:
        if rulesType == "id" or rules == "checkpoint": continue

        #if rules == "NONE": continue
        if rulesType == "fm_rules" and rules != "":
            rules_string += rules
        if rulesType == "am_rules" and world.options.logic_difficulty > 0 and rules != "":
            rules_string += " | " + rules
        if rulesType == "ag_rules" and world.options.logic_difficulty == 2 and rules != "":
            rules_string += " | " + rules

    return rules_string

def create_rule_with_strings(rules_string: str, location: str, is_all_fruits: bool) -> Rule:

    single_rules = []
    final_rule = False_()
    split_rules = rules_string.split(" | ")
    for rule in split_rules:
        #print(rule, end=" ")
        single_rule = True_()
        if rule == "NONE":
            single_rules.append(single_rule)
            continue
        if is_all_fruits:
            single_rule = hasAllFruitSwitches
            if location.__contains__("Pac-Village"):
                single_rule = single_rule & hasAllGoldenFruits

        moves = rule.split("&")
        for move in moves:
            if move == "": continue
            single_rule = single_rule & rule_convert[move]

        single_rules.append(single_rule)
    #print("")
    for rule in single_rules:
        #print(rule, end=" ")
        final_rule = final_rule | rule

    if location.__contains__("Cherry"):
        final_rule = final_rule & rule_convert["cs"]
        if location.__contains__("Cherry - Tree"):
            final_rule = final_rule & Has("Golden Cherry")
    elif location.__contains__("Strawberry"):
        final_rule = final_rule & rule_convert["ss"]
        if location.__contains__("Strawberry - Field"):
            final_rule = final_rule & Has("Golden Strawberry")
    elif location.__contains__("Orange"):
        final_rule = final_rule & rule_convert["os"]
        if location.__contains__("Orange - Tree"):
            final_rule = final_rule & Has("Golden Orange")
    elif location.__contains__("Apple"):
        final_rule = final_rule & rule_convert["as"]
        if location.__contains__("Apple - Tree"):
            final_rule = final_rule & Has("Golden Apple")
    elif location.__contains__("Melon"):
        final_rule = final_rule & rule_convert["ms"]
        if location.__contains__("Melon - Field"):
            final_rule = final_rule & Has("Golden Melon")
    #print("")
    #print(location)
    #print(final_rule)
    return final_rule