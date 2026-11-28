from __future__ import annotations

from typing import TYPE_CHECKING

from . import data, items
from BaseClasses import ItemClassification, Location, Region

if TYPE_CHECKING:
    from .world import PMW2RepacWorld

locations = {}

class PMW2RepacLocation(Location):
    game = "Pac-Man World 2 Re-Pac"

def create_all_locations(world: PMW2RepacWorld) -> None:
    create_locations(world)
    create_events(world)

def define_locations() -> None:
    for level, levelData in data.level_data.items():
        if levelData["id"] > 0:
            locations[level + " - Clear"] = levelData["id"] + data.LEVEL_OFFSET

            if levelData["id"] != data.level_data["Yellow Pac-Marine"]["id"] :
                locations[level + " - Gold Medal"] = levelData["id"] + data.TIMETRIAL_OFFSET

        for collectibleSet, collectibles in levelData["Collectibles"].items():
            offset = 0
            match collectibleSet:
                case "Cherry":
                    offset = data.CHERRY_OFFSET + (10 * levelData["id"])
                case "Strawberry":
                    offset = data.STRAWBERRY_OFFSET + (10 * levelData["id"])
                case "Orange":
                    offset = data.ORANGE_OFFSET + (10 * levelData["id"])
                case "Apple":
                    offset = data.APPLE_OFFSET + (10 * levelData["id"])
                case "Melon":
                    offset = data.MELON_OFFSET + (10 * levelData["id"])
                case "Galaxian":
                    offset = data.GALAXIAN_OFFSET

            if collectibleSet != "Galaxian" and level != "Pac-Village":
                offset += 40

            for collectibleLocation, collectibleData in collectibles.items():
                if "id" in collectibleData:
                    locations[level + " - " + collectibleSet + " - " + collectibleLocation] = collectibleData["id"] + offset

        for gashapon, gashaponData in levelData["Gashapons"].items():
            locations[level + " - Gashapon - " + gashapon] = gashaponData["id"] + data.GASHAPON_OFFSET

        for mission, missionData in levelData["Missions"].items():
            locations[level + " - Mission - " + mission] = missionData["id"] + data.MISSION_OFFSET

def create_locations(world: PMW2RepacWorld) -> None:
    for level, levelData in data.level_data.items():
        if world.options.goal_boss == 0 and levelData["id"] > data.level_data["Spooky"]["id"]:
            break
        #print(level)
        region = world.get_region(level)

        if levelData["id"] > 0:

            if "checkpoint" in levelData["Clear"]:
                region = world.get_region(level + " Checkpoint " + str(levelData["Clear"]["checkpoint"]))
            location = PMW2RepacLocation(world.player, level + " - Clear", levelData["id"] + data.LEVEL_OFFSET, region)
            region.locations.append(location)

            if levelData["id"] != data.level_data["Yellow Pac-Marine"]["id"] and world.options.gold_medal_checks:
                location = PMW2RepacLocation(world.player, level + " - Gold Medal", levelData["id"] + data.TIMETRIAL_OFFSET, region)
                region.locations.append(location)

        for collectibleSet, collectibles in levelData["Collectibles"].items():
            offset = 0
            match collectibleSet:
                case "Cherry":
                    offset = data.CHERRY_OFFSET + (10 * levelData["id"])
                case "Strawberry":
                    offset = data.STRAWBERRY_OFFSET + (10 * levelData["id"])
                case "Orange":
                    offset = data.ORANGE_OFFSET + (10 * levelData["id"])
                case "Apple":
                    offset = data.APPLE_OFFSET + (10 * levelData["id"])
                case "Melon":
                    offset = data.MELON_OFFSET + (10 * levelData["id"])
                case "Galaxian":
                    offset = data.GALAXIAN_OFFSET
            if collectibleSet != "Galaxian" and world.options.fruitsanity == 0:
                continue
            for collectibleLocation, collectibleData in collectibles.items():
                if "id" in collectibleData: #and world.options.galaxian_checks:
                    if "checkpoint" in collectibleData:
                        region: Region
                        if collectibleData["checkpoint"] == 0:
                            region = world.get_region(level)
                        else:
                            region = world.get_region(level + " Checkpoint " + str(collectibleData["checkpoint"]))
                    if level != "Pac-Village" and collectibleSet != "Galaxian":
                        offset += 40
                    location = PMW2RepacLocation(world.player, level + " - " + collectibleSet + " - " + collectibleLocation, collectibleData["id"] + offset, region)
                    region.locations.append(location)

        for gashapon, gashaponData in levelData["Gashapons"].items():
            if "id" in gashaponData: #and world.options.gashapon_checks:
                if "checkpoint" in gashaponData:
                    region = world.get_region(level + " Checkpoint " + str(gashaponData["checkpoint"]))
                location = PMW2RepacLocation(world.player, level + " - Gashapon - " + gashapon, gashaponData["id"] + data.GASHAPON_OFFSET, region)
                region.locations.append(location)

        for mission, missionData in levelData["Missions"].items():
            if "id" in missionData and world.options.mission_checks:
                if "checkpoint" in missionData:
                    region = world.get_region(level + " Checkpoint " + str(missionData["checkpoint"]))
                location = PMW2RepacLocation(world.player, level + " - Mission - "  + mission, missionData["id"] + data.MISSION_OFFSET, region)
                region.locations.append(location)

    if world.options.exclude_goal_locations:
        world.options.exclude_locations.value.update(
            ["Flying Dark Shadow - Clear", "Flying Dark Shadow - Gold Medal", "Flying Dark Shadow - Mission - Don't Die", "Flying Dark Shadow - Mission - Time Trial", "Flying Dark Shadow - Gold Medal"])
        if world.options.goal_boss == 0:
            world.options.exclude_locations.value.update(["Pac-Village - Mission - Collect All Fruits", "Spooky - Clear", "Spooky - Gold Medal", "Spooky - Mission - Time Trial", "Spooky - Mission - Don't Die"])
        #Add fruit locations

def create_events(world: PMW2RepacWorld) -> None:
    i = 1


