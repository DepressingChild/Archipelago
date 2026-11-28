#offsets?
LEVEL_OFFSET = 0
GOLDEN_FRUIT_OFFSET = 100
KEY_OFFSET = 200
COSTUME_OFFSET = 300
FRUIT_SWITCH_OFFSET = 400
MOVEMENT_OFFSET = 500

TIMETRIAL_OFFSET = 1000
MISSION_OFFSET = 2000
GASHAPON_OFFSET = 3000
GALAXIAN_OFFSET = 4000
CHERRY_OFFSET = 5000
STRAWBERRY_OFFSET = 6000
ORANGE_OFFSET = 7000
APPLE_OFFSET = 8000
MELON_OFFSET = 9000
FILLER_OFFSET = 10000
TRAP_OFFSET = 11000

#Level IDs are 1 less in game than here. ex: bear basics = 0

level_data = {
    "Pac-Village": {
        "id": 0,
        "Checkpoints": {},
        "Collectibles": {
            "Cherry": {
                "Tree 1": {
                    "id": 1,
                },
                "Tree 2": {
                    "id": 2,
                },
                "Tree 3": {
                    "id": 3,
                },
                "Tree 4": {
                    "id": 4,
                },
                "Tree 5": {
                    "id": 5,
                },
                "Tree 6": {
                    "id": 6,
                },
                "Tree 7": {
                    "id": 7,
                },
                "Tree 8": {
                    "id": 8,
                },
                "Tree 9": {
                    "id": 9,
                },
                "Tree 10": {
                    "id": 10,
                },
                "Tree 11": {
                    "id": 11,
                },
                "Tree 12": {
                    "id": 12,
                },
                "Tree 13": {
                    "id": 13,
                },
                "Tree 14": {
                    "id": 14,
                },
                "Tree 15": {
                    "id": 15,
                },
                "Tree 16": {
                    "id": 16,
                },
                "Tree 17": {
                    "id": 17,
                },
                "Tree 18": {
                    "id": 18,
                },
                "Tree 19": {
                    "id": 19,
                },
                "Tree 20": {
                    "id": 20,
                },
                "Tree 21": {
                    "id": 21,
                },
                "Tree 22": {
                    "id": 22,
                },
                "Tree 23": {
                    "id": 23,
                },
                "Tree 24": {
                    "id": 24,
                },
                "On yellow house": {
                    "id": 25,
                },
                "Floating box behind orange house": {
                    "id": 26,
                    "fm_rules": "fk&f | dt&f",
                    "am_rules": "rr | fk | dt",
                },
            },
            "Strawberry": {
                "Field 1": {
                    "id": 1,
                },
                "Field 2": {
                    "id": 2,
                },
                "Field 3": {
                    "id": 3,
                },
                "Field 4": {
                    "id": 4,
                },
                "Field 5": {
                    "id": 5,
                },
                "Field 6": {
                    "id": 6,
                },
                "Field 7": {
                    "id": 7,
                },
                "Field 8": {
                    "id": 8,
                },
                "Field 9": {
                    "id": 9,
                },
                "Field 10": {
                    "id": 10,
                },
                "Field 11": {
                    "id": 11,
                },
                "Field 12": {
                    "id": 12,
                },
                "Field 13": {
                    "id": 13,
                },
                "Field 14": {
                    "id": 14,
                },
                "Field 15": {
                    "id": 15,
                },
                "Field 16": {
                    "id": 16,
                },
                "Field 17": {
                    "id": 17,
                },
                "Field 18": {
                    "id": 18,
                },
                "Field 19": {
                    "id": 19,
                },
                "Field 20": {
                    "id": 20,
                },
                "Field 21": {
                    "id": 21,
                },
                "Field 22": {
                    "id": 22,
                },
                "Field 23": {
                    "id": 23,
                },
                "Field 24": {
                    "id": 24,
                },
                "Field 25": {
                    "id": 25,
                },
                "Wood platform": {
                    "id": 26,
                },
                "Box by windmill": {
                    "id": 27,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "On arcade": {
                    "id": 28,
                    "fm_rules": "sbb",
                    "am_rules": "NONE",
                },
                "On orange house": {
                    "id": 29
                }
            },
            "Orange": {
                "Tree 1": {
                    "id": 1,
                },
                "Tree 2": {
                    "id": 2,
                },
                "Tree 3": {
                    "id": 3,
                },
                "Tree 4": {
                    "id": 4,
                },
                "Tree 5": {
                    "id": 5,
                },
                "Tree 6": {
                    "id": 6,
                },
                "Tree 7": {
                    "id": 7,
                },
                "Tree 8": {
                    "id": 8,
                },
                "Tree 9": {
                    "id": 9,
                },
                "Tree 10": {
                    "id": 10,
                },
                "Tree 11": {
                    "id": 11,
                },
                "Tree 12": {
                    "id": 12,
                },
                "Box behind Prof. Pac house": {
                    "id": 13,
                    "fm_rules": "bb | rr | fk | dt"
                },
                "Box behind wood platform": {
                    "id": 14,
                    "fm_rules": "bb | rr | fk | dt"
                },
                "Prof. Pac house chimney": {
                    "id": 15,
                },
                "Floating box near pink house": {
                    "id": 16,
                    "fm_rules": "sbb&fk | sbb&dt | sbb&f",
                    "am_rules": "rr | fk | dt",
                },
                "Floating box behind green house": {
                    "id": 17,
                    "fm_rules": "sbb&fk | sbb&dt",
                    "am_rules": "rr | fk | dt",
                },
            },
            "Apple": {
                "Tree 1": {
                    "id": 1,
                },
                "Tree 2": {
                    "id": 2,
                },
                "Tree 3": {
                    "id": 3,
                },
                "Tree 4": {
                    "id": 4,
                },
                "Tree 5": {
                    "id": 5,
                },
                "Tree 6": {
                    "id": 6,
                },
                "Tree 7": {
                    "id": 7,
                },
                "Tree 8": {
                    "id": 8,
                },
                "Tree 9": {
                    "id": 9,
                },
                "Tree 10": {
                    "id": 10,
                },
                "Tree 11": {
                    "id": 11,
                },
                "Tree 12": {
                    "id": 12,
                },
                "Tree 13": {
                    "id": 13,
                },
                "Tree 14": {
                    "id": 14,
                },
                "Tree 15": {
                    "id": 15,
                },
                "Tree 16": {
                    "id": 16,
                },
                "Box behind arcade": {
                    "id": 17,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Above well": {
                    "id": 18,
                },
                "On light blue house": {
                    "id": 19,
                },
                "Floating box behind Prof. Pac house": {
                    "id": 20,
                    "fm_rules": "sbb",
                },
                "Floating box by costume house": {
                    "id": 21,
                    "fm_rules": "bb&fk | bb&dt",
                    "am_rules": "rr | fk | dt",
                },
                "Floating box by exit": {
                    "id": 22,
                    "fm_rules": "sbb&fk | sbb&dt",
                    "am_rules": "sbb&rr",
                },
            },
            "Melon": {
                "Field 1": {
                    "id": 1,
                },
                "Field 2": {
                    "id": 2,
                },
                "Field 3": {
                    "id": 3,
                },
                "Field 4": {
                    "id": 4,
                },
                "Field 5": {
                    "id": 5,
                },
                "Field 6": {
                    "id": 6,
                },
                "Field 7": {
                    "id": 7,
                },
                "Field 8": {
                    "id": 8,
                },
                "Field 9": {
                    "id": 9,
                },
                "Field 10": {
                    "id": 10,
                },
                "Field 11": {
                    "id": 11,
                },
                "Field 12": {
                    "id": 12,
                },
                "Field 13": {
                    "id": 13,
                },
                "Field 14": {
                    "id": 14,
                },
                "Field 15": {
                    "id": 15,
                },
                "Field 16": {
                    "id": 16,
                },
                "Field 17": {
                    "id": 17,
                },
                "Field 18": {
                    "id": 18,
                },
                "Field 19": {
                    "id": 19,
                },
                "Field 20": {
                    "id": 20,
                },
                "Field 21": {
                    "id": 21,
                },
                "Field 22": {
                    "id": 22,
                },
                "Field 23": {
                    "id": 23,
                },
                "Field 24": {
                    "id": 24,
                },
                "Field 25": {
                    "id": 25,
                },
                "Under bridge": {
                    "id": 26,
                },
                "On windmill": {
                    "id": 27,
                },
                "On costume house": {
                    "id": 28,
                },
                "Prof. Pac house telescope": {
                    "id": 29,
                },
                "On pink house": {
                    "id": 30,
                    "fm_rules": "sbb",
                    "am_rules": "NONE",
                },
                "Green house chimney": {
                    "id": 31,
                    "fm_rules": "sbb",
                    "am_rules": "NONE",
                },
                "Floating box by windmill": {
                    "id": 32,
                    "fm_rules": "fk | dt",
                    "am_rules": "bb&f | rr"
                },
            },
            "Galaxian": {}
        },
        "Gashapons": {},
        "Missions": {
            "Collect All Fruits":{
                "id": 0,
                "fm_rules": "sbb&fk | sbb&dt",
                "am_rules": "sbb&rr",
                "ag_rules": ""
            }
        }
    },
    "The Bear Basics": {
        "id": 1,
        "Checkpoints": {
            1: {},
            2: {
                "fm_rules": "bb",
            },
            3: {},
        },
        "Clear": {
            "checkpoint": 3,
        },
        "Gold Medal": {
            "checkpoint": 3,
        },
        "Collectibles": {
            "Cherry": {
                "Above rock by ghosts 1": {
                    "id": 1,
                    "checkpoint": 2,
                },
                "Above rock by ghosts 2": {
                    "id": 2,
                    "checkpoint": 2,
                },
                "Floating box high above water": {
                    "id": 3,
                    "checkpoint": 2,
                    "fm_rules": "fk | dt",
                },
                "Floating box above water": {
                    "id": 4,
                    "checkpoint": 2,
                },
            },
            "Strawberry": {
                "In crevice": {
                    "id": 1,
                    "checkpoint": 1,
                },
                "Above tree": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "bb | rr",
                },
                "Cubs after dot-chain": {
                    "id": 3,
                    "checkpoint": 2,
                },
                "Box near cubs": {
                    "id": 4,
                    "checkpoint": 2,
                },
                "Above rock by ghosts": {
                    "id": 5,
                    "checkpoint": 2,
                },
                "Underwater": {
                    "id": 6,
                    "checkpoint": 3,
                },
                "Box by end cubs": {
                    "id": 7,
                    "checkpoint": 3,
                },
            },
            "Orange": {
                "Above trap 1": {
                    "id": 1,
                    "checkpoint": 2,
                },
                "Above trap 2": {
                    "id": 2,
                    "checkpoint": 2,
                },
                "Above trap 3": {
                    "id": 3,
                    "checkpoint": 2,
                },
            },
            "Apple": {
                "Box behind start": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Box across crevice": {
                    "id": 2,
                    "checkpoint": 0,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Box above water": {
                    "id": 3,
                    "checkpoint": 2,
                },
                "Above pond": {
                    "id": 4,
                    "checkpoint": 3,
                },
                "Box underwater": {
                    "id": 5,
                    "checkpoint": 3,
                },
                "Box by end cubs": {
                    "id": 6,
                    "checkpoint": 3,
                },
                "Floating box by end cubs": {
                    "id": 7,
                    "checkpoint": 3,
                    "fm_rules": "fk | dt",
                    "am_rules": "rr",
                },
            },
            "Melon": {
                "Early ledge": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "High ledge": {
                    "id": 2,
                    "checkpoint": 2,
                    "fm_rules": "sbb",
                    "am_rules": "NONE",
                },
                "Box underwater": {
                    "id": 3,
                    "checkpoint": 3,
                },
                "Floating box by end cubs": {
                    "id": 4,
                    "checkpoint": 3,
                    "fm_rules": "fk | dt",
                    "am_rules": "rr",
                },
            },
            "Galaxian": {}
        },
        "Gashapons": {
            "Orange Chest": {
                "id": 0,
                "checkpoint": 2,
            },
            "Melon Chest": {
                "id": 1,
                "checkpoint": 3,
                "fm_rules": "sbb&fk | sbb&dt",
                "am_rules": "fk | dt | rr",
            }
        },
        "Missions": {
             #might need reworking
            "Clear Stage": {
                "id": 1,
                "checkpoint": 3,
            },
            "Score 10,000": {
                "id": 2,
                "checkpoint": 3,
                "fm_rules": "ss | os | as | ms",
            },
            "Collect All Fruits": {
                "id": 3,
                "checkpoint": 3,
                "fm_rules": "sbb&fk | sbb&dt",
                "am_rules": "fk | dt | rr",
            }
        }
    },
    "Canyon Chaos": {
        "id": 2,
        "Checkpoints": {
            1: {},
            2: {},
        },
        "Clear": {
            "checkpoint": 2,
            "fm_rules": "bb | rr | fk | dt",
        },
        "Gold Medal": {
            "checkpoint": 2,
            "fm_rules": "bb&fk | bb&dt",
            "am_rules": "bb&rr",
        },
        "Collectibles":{
            "Cherry": {
                "Start above tree": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Early canyon floating box": {
                    "id": 2,
                    "checkpoint": 0,
                    "fm_rules": "bb | fk | dt",
                },
                "Above trap near bear": {
                    "id": 3,
                    "checkpoint": 1,
                },
                "RGB near ghosts": {
                    "id": 4,
                    "checkpoint": 1,
                    "fm_rules": "bb | rr | fk | dt",
                },
            },
            "Strawberry": {
                "Box in pit": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | fk | dt | rr",
                },
                "End canyon floating box": {
                    "id": 2,
                    "checkpoint": 2,
                    "fm_rules": "rr | fk | dt",
                    "am_rules": "bb",
                },
            },
            "Orange": {
                "Left start box": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | fk | dt | rr",
                },
                "Early canyon floating box": {
                    "id": 2,
                    "checkpoint": 0,
                    "fm_rules": "bb | fk | dt",
                },
                "Box near bear": {
                    "id": 3,
                    "checkpoint": 1,
                    "fm_rules": "bb | fk | dt | rr",
                },
            },
            "Apple": {
                "Early canyon box": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | fk | dt | rr",
                },
                "RGB in box": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "bb | fk | dt | rr",
                },
                "Pac-Dots around boxes": {
                    "id": 3,
                    "checkpoint": 1,
                },
                "Box on high ledge": {
                    "id": 4,
                    "checkpoint": 1,
                    "fm_rules": "sbb",
                    "am_rules": "fk",
                },
            },
            "Melon": {
                "Early high ledge": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "sbb",
                    "am_rules": "bb",
                },
                "Sequence buttons": {
                    "id": 2,
                    "checkpoint": 0,
                    "fm_rules": "bb",
                },
                "Floating box above ledge end canyon": {
                    "id": 3,
                    "checkpoint": 1,
                    "fm_rules": "rr | fk | dt",
                    "am_rules": "bb&f | sbb",
                },
                "RGB on ledge": {
                    "id": 4,
                    "checkpoint": 2,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "End canyon floating box": {
                    "id": 5,
                    "checkpoint": 2,
                    "fm_rules": "rr | fk | dt",
                    "am_rules": "bb&f | sbb",
                },
                "End canyon above trap": {
                    "id": 6,
                    "checkpoint": 2,
                },
            },
            "Galaxian" : {
                "Pac-Bear": {
                    "id": 0,
                    "checkpoint": 1,
                    "fm_rules": "bb | fk | rr | dt",
                },
            }
        },
        "Gashapons": {
            "Orange Chest": {
                "id": 2,
                "checkpoint": 1,
                "fm_rules": "bb | fk | dt",
            },
            "Melon Chest": {
                "id": 3,
                "checkpoint": 2,
                "fm_rules": "sbb&fk | sbb&dt",
                "am_rules": "bb&fk | bb&dt | bb&rr | bb&f | sbb",
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 4,
                "checkpoint": 2,
                "fm_rules": "sbb&fk | sbb&dt",
                "am_rules": "bb&fk | sbb",
            },
            "Destroy Bear Traps": {
                "id": 5,
                "checkpoint": 2,
                "fm_rules": "bb&fk | bb&dt | sbb",
            },
            "Time Trial": {
                "id": 6,
                "checkpoint": 2,
                "fm_rules": "bb | fk | dt | rr",
            }
        }
    },
    "Pac-Dot Pond": {
        "id": 3,
        "Checkpoints": {
            1: {
                "fm_rules": "bb&rr",
                "am_rules": "sbb",
            },
            2: {},
        },
        "Clear": {
            "checkpoint": 2,
        },
        "Gold Medal": {
            "checkpoint": 2,
        },
        "Collectibles":{
            "Cherry": {
                "Waterfall": {
                    "id": 1,
                    "checkpoint": 1,
                },
                "Floating box above pond": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt | sbb",
                    "am_rules": "NONE",
                },
                "RGB": {
                    "id": 3,
                    "checkpoint": 2,
                },
                "Over ramp": {
                    "id": 4,
                    "checkpoint": 2,
                },
            },
            "Strawberry": {
                "Floating box line": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "fk | dt | sbb",
                },
                "In bush": {
                    "id": 2,
                    "checkpoint": 2,
                },
                "Over ramp": {
                    "id": 3,
                    "checkpoint": 2,
                },
            },
            "Orange": {
                "Above start": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Floating box line": {
                    "id": 2,
                    "checkpoint": 0,
                    "fm_rules": "fk | dt | sbb",
                },
                "Box near waterfall": {
                    "id": 3,
                    "checkpoint": 1,
                },
                "Box underwater": {
                    "id": 4,
                    "checkpoint": 1,
                },
            },
            "Apple": {
                "Floating box line": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "fk | dt | sbb",
                },
                "Floating box above pond": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt | sbb",
                    "am_rules": "NONE",
                },
                "Box underwater": {
                    "id": 3,
                    "checkpoint": 2,
                },
            },
            "Melon": {
                "Bear": {
                    "id": 1,
                    "checkpoint": 1,
                },
                "Box underwater": {
                    "id": 2,
                    "checkpoint": 1,
                },
                "Sequence buttons": {
                    "id": 3,
                    "checkpoint": 1,
                },
                "Ledge near RGBs": {
                    "id": 4,
                    "checkpoint": 2,
                },
                "End ledge": {
                    "id": 5,
                    "checkpoint": 2,
                },
            },
            "Galaxian" :{
                "Underwater box": {
                    "id": 1,
                    "checkpoint": 1,
                },
            }
        },
        "Gashapons":{
            "Apple Chest": {
                "id": 4,
                "checkpoint": 1,
                "fm_rules": "fk | dt",
                "am_rules": "sbb",
            },
            "Melon Chest": {
                "id": 5,
                "checkpoint": 2,
                "fm_rules": "fk | dt",
                "am_rules": "sbb",
            }
        },
        "Missions":{
            "Collect All Fruits": {
                "id": 7,
                "checkpoint": 2,
                "fm_rules": "fk | dt",
                "am_rules": "sbb",
            },
            "Defeat All Enemies": {
                "id": 8,
                "checkpoint": 2,
                "fm_rules": "fk | dt",
                "am_rules": "NONE",
            },
            "Time Trial": {
                "id": 9,
                "checkpoint": 2,
            }
        }
    },
    "Clyde's Frog": {
        "id": 4,
        "Checkpoints": {},
        "Clear": {
            "fm_rules": "bb | fk | dt | rr",
        },
        "Gold Medal": {
            "fm_rules": "bb | fk | dt | rr",
        },
        "Collectibles":{},
        "Gashapons":{},
        "Missions":{
            "Don't Die": {
                "id": 10,
                "fm_rules": "bb | fk | dt | rr",
            },
            "Clear Stage": {
                "id": 11,
                "fm_rules": "bb | fk | dt | rr",
            }
        }
    },
    "B-Doing Woods": {
        "id": 5,
        "Checkpoints": {
            1: {
                "fm_rules": "bb",
            },
            2: {},
            3: {
                "fm_rules": "rr",
                "am_rules": "fk | dt | f | sbb"
            },
            4: {},
            5: {},
        },
        "Clear": {
            "checkpoint": 5,
        },
        "Gold Medal": {
            "checkpoint": 5,
            "fm_rules": "fk",
            "am_rules": "sbb&f | dt | rr",
        },
        "Collectibles":{
            "Cherry": {
                "Early B-Doings": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb",
                },
                "Above B-Doing before trees": {
                    "id": 2,
                    "checkpoint": 0,
                    "fm_rules": "bb",
                },
                "Box first tree": {
                    "id": 3,
                    "checkpoint": 1,
                },
                "Box second tree": {
                    "id": 4,
                    "checkpoint": 2,
                },
                "Second tree": {
                    "id": 5,
                    "checkpoint": 2,
                },
                "First ghosts": {
                    "id": 6,
                    "checkpoint": 3,
                },
                "Floating box high B-Doings": {
                    "id": 7,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt"
                },
            },
            "Strawberry": {
                "Early B-Doings": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb",
                },
                "Floating box first tree": {
                    "id": 2,
                    "checkpoint": 1,
                },
                "Floating box second tree": {
                    "id": 3,
                    "checkpoint": 1,
                },
                "First ghosts": {
                    "id": 4,
                    "checkpoint": 3,
                },
                "Floating box high B-Doings": {
                    "id": 5,
                    "checkpoint": 4,
                },
            },
            "Orange": {
                "Early B-Doings": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb",
                },
                "Box first tree": {
                    "id": 2,
                    "checkpoint": 1,
                },
                "Above B-Doings before first ghosts": {
                    "id": 3,
                    "checkpoint": 3,
                },
                "Above end B-Doings": {
                    "id": 4,
                    "checkpoint": 5,
                },
            },
            "Apple": {
                "Box on start ledge": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | rr | fk",
                },
                "Floating box first tree": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt | rr",
                    "am_rules": "NONE",
                },
                "First tree": {
                    "id": 3,
                    "checkpoint": 3,
                },
            },
            "Melon": {
                "Floating box second tree": {
                    "id": 1,
                    "checkpoint": 2,
                    "fm_rules": "fk | sbb&dt",
                    "am_rules": "dt | sbb&f",
                },
                "Floating box first tree": {
                    "id": 2,
                    "checkpoint": 3,
                },
                "Floating box high B-Doings": {
                    "id": 3,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                    "am_rules": "NONE",
                },
                "Box on tree before end ghosts": {
                    "id": 4,
                    "checkpoint": 4,
                },
                "Above end B-Doings": {
                    "id": 5,
                    "checkpoint": 5,
                },
                "Box behind goal": {
                    "id": 6,
                    "checkpoint": 5,
                },
            },
            "Galaxian" :{
                "Apple Chest": {
                    "id": 2,
                    "checkpoint": 3,
                },
            }
        },
        "Gashapons":{
            "Strawberry Chest": {
                "id": 6,
                "checkpoint": 4,
                "fm_rules": "fk | dt",
            },
            "Melon Chest": {
                "id": 7,
                "checkpoint": 5,
                "fm_rules": "fk | sbb&dt",
                "am_rules": "dt",
            }
        },
        "Missions":{
            "Collect All Fruits": {
                "id": 12,
                "checkpoint": 5,
                "fm_rules": "fk | sbb&dt",
                "am_rules": "dt",
            },
            "Score 20,000": {
                "id": 13,
                "checkpoint": 5,
                "fm_rules": "fk&ms&os | fk&ms&ss&cs | fk&ms&ss&as | sbb&rr&dt&ms&os | sbb&rr&dt&ms&ss&cs | sbb&rr&dt&ms&ss&as | rr&dt&ms&os&cs | rr&dt&ms&os&ss | rr&dt&ms&os&as | rr&dt&ms&ss&cs&as", #Need to find a better way to create rules like this.
                "am_rules": "dt&ms&os | dt&ms&ss&cs | dt&ms&ss&as | f&cs&ss&as&ms | f&ss&os&ms | f&os&as&ms | sbb&cs&ss&as&ms | sbb&ss&os&ms | sbb&os&as&ms",
                "ag_rules": ""
            },
            "Time Trial": {
                "id": 14,
                "checkpoint": 5,
            }
        }
    },
    "Treewood Forest": {
        "id": 6,
        "Checkpoints": {
            1: {
                "fm_rules": "bb",
            },
            2: {},
            3: {
                "fm_rules": "rr",
                "am_rules": "fk | dt | sbb&f",
            },
            4: {},
            5: {},
            6: {},
        },
        "Clear": {
            "checkpoint": 6,
        },
        "Gold Medal": {
            "checkpoint": 6,
        },
        "Collectibles":{
            "Cherry": {
                "Start": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "After start B-Doings": {
                    "id": 2,
                    "checkpoint": 1,
                },
                "Saw before ghosts 1": {
                    "id": 3,
                    "checkpoint": 2,
                    "fm_rules": "rr",
                    "am_rules": "fk | dt | sbb&f",
                },
                "Saw before ghosts 2": {
                    "id": 4,
                    "checkpoint": 2,
                    "fm_rules": "rr",
                    "am_rules": "fk | dt | sbb&f",
                },
                "Saw after ghosts 1": {
                    "id": 5,
                    "checkpoint": 3,
                },
                "Saw after ghosts 2": {
                    "id": 6,
                    "checkpoint": 3,
                },
                "Ramp after pressing button": {
                    "id": 7,
                    "checkpoint": 5,
                },
            },
            "Strawberry": {
                "Above start B-Doings": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Hollow tree": {
                    "id": 2,
                    "checkpoint": 2,
                    "fm_rules": "rr",
                    "am_rules": "fk | dt | sbb&f",
                },
                "Floating box before ghosts": {
                    "id": 3,
                    "checkpoint": 2,
                    "fm_rules": "rr",
                    "am_rules": "fk | dt | sbb&f",
                },
                "Side path floating box": {
                    "id": 4,
                    "checkpoint": 4,
                },
            },
            "Orange": {
                "First tree high branch": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb&rr | sbb",
                    "am_rules": "bb&fk | bb&dt | bb&f",
                },
                "Above start B-Doings": {
                    "id": 2,
                    "checkpoint": 0,
                    "fm_rules": "bb",
                },
                "Floating box by cubs": {
                    "id": 3,
                    "checkpoint": 1,
                },
                "Above B-Doing hollow tree": {
                    "id": 4,
                    "checkpoint": 2,
                    "fm_rules": "rr",
                    "am_rules": "fk | dt | sbb&f",
                },
                "Side path floating box": {
                    "id": 5,
                    "checkpoint": 4,
                },
            },
            "Apple": {
                "After angled B-Doings": {
                    "id": 1,
                    "checkpoint": 1,
                },
                "First saw circle": {
                    "id": 2,
                    "checkpoint": 3,
                },
                "Box between circle saws": {
                    "id": 3,
                    "checkpoint": 4,
                },
                "Ramp after pressing button": {
                    "id": 4,
                    "checkpoint": 5,
                },
            },
            "Melon": {
                "Top of first tree": {
                    "id": 1,
                    "checkpoint": 2,
                    "fm_rules": "rr",
                    "am_rules": "fk | dt | sbb&f",
                },
                "On tree before ghosts": {
                    "id": 2,
                    "checkpoint": 2,
                    "fm_rules": "rr",
                    "am_rules": "fk | dt | sbb&f",
                },
                "Ledge above circle saw": {
                    "id": 3,
                    "checkpoint": 4,
                },
                "Back of tree with galaxian": {
                    "id": 4,
                    "checkpoint": 4,
                },
                "Lower branch before goal": {
                    "id": 5,
                    "checkpoint": 6,
                },
            },
            "Galaxian" :{
                "Orange Chest": {
                    "id": 3,
                    "checkpoint": 4,
                },
            }
        },
        "Gashapons": {
            "Cherry Chest": {
                "id": 8,
                "checkpoint": 5,
            },
            "Melon Chest": {
                "id": 9,
                "checkpoint": 6,
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 15,
                "checkpoint": 6,
            },
            "Destroy Crates": {
                "id": 16,
                "checkpoint": 6,
            },
            "Time Trial": {
                "id": 17,
                "checkpoint": 6,
            }
        }
    },
    "Butane Pain": {
        "id": 7,
        "Checkpoints": {
            1: {},
            2: {
                "fm_rules": "bb&rr",
                "am_rules": "rr | bb&f | sbb&fk",
            },
            3:{
                "fm_rules": "bb",
            },
            4: {},
            5: {
                "fm_rules": "bb&rr",
                "am_rules": "bb&dt&f | sbb&fk&f | sbb&fk&dt",
            },
            6: {},
        },
        "Clear": {
            "checkpoint": 6,
        },
        "Gold Medal": {
            "checkpoint": 6,
        },
        "Collectibles":{
            "Cherry": {
                "Box behind start": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Short branch ledge": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "bb&rr",
                    "am_rules": "rr | bb&f | sbb&fk",
                },
                "Above saws 1": {
                    "id": 3,
                    "checkpoint": 4,
                },
                "Above saws 2": {
                    "id": 4,
                    "checkpoint": 4,
                },
                "Above saws 3": {
                    "id": 5,
                    "checkpoint": 4,
                },
                "Above saws 4": {
                    "id": 6,
                    "checkpoint": 4,
                },
                "Box on tree after blue B-Doings": {
                    "id": 7,
                    "checkpoint": 5,
                },
            },
            "Strawberry": {
                "Floating box third tree": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Hollow tree": {
                    "id": 2,
                    "checkpoint": 2,
                },
                "Ghost area": {
                    "id": 3,
                    "checkpoint": 4,
                },
                "Floating box before chest": {
                    "id": 4,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt | sbb",
                    "am_rules": "NONE",
                },
            },
            "Orange": {
                "Hollow tree": {
                    "id": 1,
                    "checkpoint": 2,
                },
                "Floating box after hollow tree": {
                    "id": 2,
                    "checkpoint": 3,
                },
                "Box by saws": {
                    "id": 3,
                    "checkpoint": 4,
                },
                "Box before long rail": {
                    "id": 4,
                    "checkpoint": 5,
                },
            },
            "Apple": {
                "Floating box first tree": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "fk | dt | bb&rr | sbb&f",
                    "am_rules": "bb&f",
                },
                "Floating box second tree": {
                    "id": 2,
                    "checkpoint": 0,
                    "fm_rules": "sbb | rr | fk | dt",
                    "am_rules": "bb&f",
                },
                "Dot-chain": {
                    "id": 3,
                    "checkpoint": 0,
                    "fm_rules": "bb",
                },
                "Box on second tree": {
                    "id": 4,
                    "checkpoint": 1,
                    "fm_rules": "bb&rr",
                    "am_rules": "bb&f | sbb&fk",
                },
            },
            "Melon": {
                "Box lone tree": {
                    "id": 1,
                    "checkpoint": 2,
                    "fm_rules": "bb",
                },
                "Box on tree after hollow tree": { #I can't anymore
                    "id": 2,
                    "checkpoint": 3,
                },
                "Rope slide": {
                    "id": 3,
                    "checkpoint": 4,
                },
                "Ghost area": {
                    "id": 4,
                    "checkpoint": 4,
                },
                "Box by bats": {
                    "id": 5,
                    "checkpoint": 5,
                },
                "Floating box before goal": {
                    "id": 6,
                    "checkpoint": 6,
                    "fm_rules": "fk | dt",
                    "am_rules": "NONE",
                },
            },
            "Galaxian" :{
                "Apple Chest": {
                    "id": 4,
                    "checkpoint": 1,
                    "fm_rules": "bb&rr",
                    "am_rules": "bb&f | sbb&fk",
                },
            }
        },
        "Gashapons": {
            "Melon Chest": {
                "id": 10,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
            },
            "Strawberry Chest": {
                "id": 11,
                "checkpoint": 5,
                "fm_rules": "fk | dt | sbb",
                "am_rules": "NONE",
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 18,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
            },
            "Defeat Enemies": {
                "id": 19,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
                "am_rules": "sbb&rr",
            },
            "Time Trial": {
                "id": 20,
                "checkpoint": 6,
            }
        }
    },
    "Inky's Whimsy": {
        "id": 8,
        "Checkpoints": {},
        "Clear": {
            "fm_rules": "bb&fk",
            "am_rules": "sbb&dt",
            #"ag_rules": "fk", I'm not gonna torture you just yet Mr. Bubdicoot...
        },
        "Gold Medal": {
            "fm_rules": "bb&fk",
            "am_rules": "sbb&dt",
        },
        "Collectibles":{},
        "Gashapons": {},
        "Missions": {
            "Don't Die": {
                "id": 21,
                "fm_rules": "bb&fk",
                "am_rules": "sbb&dt",
                #"ag_rules": "fk",
            },
            "Time Trial": {
                "id": 22,
                "fm_rules": "bb&fk",
                "am_rules": "sbb&dt",
            }
        }
    },
    "Ice River Run": {
        "id": 9,
        "Checkpoints": {
            1: {},
            2: {},
            3: {},
            4: {},
            5: {},
            6: {},
            7: {},
            8: {},
            9: {},
            10: {},
        },
        "Clear": {
            "checkpoint": 10,
        },
        "Gold Medal": {
            "checkpoint": 10,
            "fm_rules": "rr",
            "am_rules": "NONE",
        },
        "Collectibles":{
            "Cherry": {
                "Floating box by button": {
                    "id": 1,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt | sbb",
                    "am_rules": "rr",
                },
                "Box on small side rock": {
                    "id": 2,
                    "checkpoint": 2,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Box in side snow": {
                    "id": 3,
                    "checkpoint": 3,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Floating box next to checkpoint": {
                    "id": 4,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt | sbb",
                    "am_rules": "rr",
                },
                "Middle rams": {
                    "id": 5,
                    "checkpoint": 6,
                },
                "Floating box before chest": {
                    "id": 6,
                    "checkpoint": 6,
                    "fm_rules": "bb | rr | fk | dt",
                },
            },
            "Strawberry": {
                "On cabin": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Start rams": {
                    "id": 2,
                    "checkpoint": 0,
                },
                "Above B-Doings": {
                    "id": 3,
                    "checkpoint": 1,
                },
                "Floating box by lone fish": {
                    "id": 4,
                    "checkpoint": 2,
                    "fm_rules": "fk | dt | sbb",
                    "am_rules": "rr",
                },
                "Floating box before end ghosts": {
                    "id": 5,
                    "checkpoint": 9,
                },
            },
            "Orange": {
                "Floating box before first ghosts": {
                    "id": 1,
                    "checkpoint": 3,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Floating box by big side rock": {
                    "id": 2,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt | sbb",
                    "am_rules": "rr",
                },
                "Box on big side rock": {
                    "id": 3,
                    "checkpoint": 5,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Floating box after second avalanche": {
                    "id": 4,
                    "checkpoint": 6,
                    "fm_rules": "fk | dt | sbb",
                    "am_rules": "bb | rr",
                },
                "Rocks before bomb cub": {
                    "id": 5,
                    "checkpoint": 8,
                },
            },
            "Apple": {
                "Side path dot-chain": {
                    "id": 1,
                    "checkpoint": 4,
                    "fm_rules": "bb",
                },
                "Floating box after side path": {
                    "id": 2,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt | sbb",
                    "am_rules": "rr",
                },
                "Floating box before bomb cub": {
                    "id": 3,
                    "checkpoint": 7,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Floating box between bomb cubs": {
                    "id": 4,
                    "checkpoint": 8,
                    "fm_rules": "rr | fk | dt | sbb",
                    "am_rules": "bb",
                },
            },
            "Melon": {
                "Start side path": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Bear with galaxian": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "bb&rr | bb&fk, bb&dt",
                    "am_rules": "sbb",
                },
                "Box across small platforms": {
                    "id": 3,
                    "checkpoint": 4,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Side path box with button": {
                    "id": 4,
                    "checkpoint": 4,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Box by mid rams": {
                    "id": 5,
                    "checkpoint": 6,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Box on end high rock": {
                    "id": 6,
                    "checkpoint": 10,
                    "fm_rules": "sbb",
                    "am_rules": "bb | rr | fk | dt",
                },
            },
            "Galaxian" :{
                "Shrink Pellet Pac-Bear": {
                    "id": 5,
                    "checkpoint": 1,
                    "fm_rules": "bb&fk | bb&dt | bb&rr",
                    "am_rules": "sbb",
                },
            }
        },
        "Gashapons": {
            "Cherry Chest": {
                "id": 12,
                "checkpoint": 6,
                "fm_rules": "sbb | fk | dt",
                "am_rules": "rr",
            },
            "Melon Chest": {
                "id": 13,
                "checkpoint": 10,
                "fm_rules": "sbb&fk | sbb&dt | sbb&rr",
                "am_rules": "bb&fk | bb&dt | bb&rr | sbb",
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 23,
                "checkpoint": 10,
                "fm_rules": "sbb&fk | sbb&dt",
                "am_rules": "bb&fk | bb&dt | bb&rr | sbb",
            },
            "Destroy Crates": {
                "id": 24,
                "checkpoint": 10,
                "fm_rules": "sbb",
                "am_rules": "fk | dt | rr",
            },
            "Time Trial": {
                "id": 25,
                "checkpoint": 10,

            }
        }
    },
    "Avalanche Alley": {
        "id": 10,
        "Checkpoints": {
            1: {},
            2: {},
            3: {
                "fm_rules": "bb",
            },
            4: {
                "fm_rules": "rr",
                "am_rules": "NONE",
            },
            5: {},
            6: {},
        },
        "Clear": {
            "checkpoint": 6,
        },
        "Gold Medal": {
            "checkpoint": 6,
            "am_rules": "fk",
        },
        "Collectibles":{
            "Cherry": {
                "On rock between ice": {
                    "id": 1,
                    "checkpoint": 5,
                },
                "Floating box over gap third avalanche": {
                    "id": 2,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt",
                },
                "Floating box above ice": {
                    "id": 3,
                    "checkpoint": 6,
                    "fm_rules": "fk | dt"
                },
                "Wind gusts": {
                    "id": 4,
                    "checkpoint": 6,
                },
            },
            "Strawberry": {
                "Ice after first tree": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Box before second dot-chain": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Floating box ice platform landmines": {
                    "id": 3,
                    "checkpoint": 2,
                    "fm_rules": "fk | dt",
                },
                "Floating box before bomb cub": {
                    "id": 4,
                    "checkpoint": 2,
                    "fm_rules": "fk | dt",
                },
                "Bear after ramp": {
                    "id": 5,
                    "checkpoint": 3,
                    "fm_rules": "rr",
                    "am_rules": "fk | dt | sbb",
                },
                "Button dot-chain": {
                    "id": 6,
                    "checkpoint": 3,
                    "fm_rules": "rr",
                    "am_rules": "NONE",
                },
                "Box by bomb cubs": {
                    "id": 7,
                    "checkpoint": 4,
                },
            },
            "Orange": {
                "Floating box after second tree": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "fk | dt",
                    "am_rules": "rr",
                },
                "Floating box over hole": {
                    "id": 2,
                    "checkpoint": 0,
                    "fm_rules": "fk | dt | sbb&f",
                    "am_rules": "rr | sbb",
                },
                "Floating box after triple trees": {
                    "id": 3,
                    "checkpoint": 0,
                    "fm_rules": "fk | dt",
                },
                "Floating box side ice platform": {
                    "id": 4,
                    "checkpoint": 2,
                    "fm_rules": "fk | dt",
                },
                "Floating box bomb cub side path": {
                    "id": 5,
                    "checkpoint": 2,
                    "fm_rules": "fk | dt",
                },
                "Box between RGBs": {
                    "id": 6,
                    "checkpoint": 3,
                    "fm_rules": "rr",
                    "am_rules": "NONE",
                },
            },
            "Apple": {
                "Ice after second tree": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Box by RGB": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "bb | rr | fk | dt"
                },
                "Above B-Doings": {
                    "id": 3,
                    "checkpoint": 2,
                    "fm_rules": "bb",
                },
            },
            "Melon": {
                "Floating box over hole": {
                    "id": 1,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt",
                    "am_rules": "rr",
                },
                "Floating boc bomb cub side path": {
                    "id": 2,
                    "checkpoint": 2,
                    "fm_rules": "fk | dt",
                },
                "Ice after B-Doings": {
                    "id": 3,
                    "checkpoint": 2,
                    "fm_rules": "bb",
                },
                "Bear after RGBs": {
                    "id": 4,
                    "checkpoint": 4,
                },
                "Floating box over gap third avalanche": {
                    "id": 5,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt",
                },
                "Floating box above ice fourth avalanche": {
                    "id": 6,
                    "checkpoint": 6,
                    "fm_rules": "fk | dt",
                },
            },
            "Galaxian" :{
                "Orange Chest": {
                    "id": 6,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                },
            }
        },
        "Gashapons": {
            "Melon Chest": {
                "id": 14,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
            },
            "Strawberry Chest": {
                "id": 15,
                "checkpoint": 5,
                "fm_rules": "fk | dt",
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 26,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
            },
            "Defeat Enemies": {
                "id": 27,
                "checkpoint": 6,
                "fm_rules": "rr&fk",
                "am_rules": "fk&f | fk&dt",
            },
            "Time Trial": {
                "id": 28,
                "checkpoint": 6,
            }
        }
    },
    "Blade Mountain": {
        "id": 11,
        "Checkpoints": {
            1: {},
            2: {},
            3: {},
            4: {},
            5: {},
            6: {},
        },
        "Clear": {
            "checkpoint": 6,
        },
        "Gold Medal": {
            "checkpoint": 6,
            "fm_rules": "fk | dt",
        },
        "Collectibles":{
            "Cherry": {
                "Floating box checkpoint 1": {
                    "id": 1,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt",
                },
                "Checkpoint 1 after strawberry": {
                    "id": 2,
                    "checkpoint": 1,
                },
                "Checkpoint 1 after orange": {
                    "id": 3,
                    "checkpoint": 1,
                },
                "Checkpoint 2": {
                    "id": 4,
                    "checkpoint": 2,
                },
                "Floating box checkpoint 4": {
                    "id": 5,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                },
            },
            "Strawberry": {
                "Checkpoint 1 before orange": {
                    "id": 1,
                    "checkpoint": 1,
                },
                "Checkpoint 1 before cherry": {
                    "id": 2,
                    "checkpoint": 1,
                },
                "Floating box checkpoint 1": {
                    "id": 3,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt",
                },
                "Side floating box checkpoint 4": {
                    "id": 4,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                },
                "Checkpoint 4": {
                    "id": 5,
                    "checkpoint": 4,
                },
                "Checkpoint 5": {
                    "id": 6,
                    "checkpoint": 5,
                },
                "Floating box checkpoint 5": {
                    "id": 7,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt",
                },
            },
            "Orange": {
                "Checkpoint 1": {
                    "id": 1,
                    "checkpoint": 1,
                },
                "Checkpoint 1 between cherries": {
                    "id": 2,
                    "checkpoint": 1,
                },
                "Side floating box checkpoint 2": {
                    "id": 3,
                    "checkpoint": 2,
                    "fm_rules": "fk | dt",
                },
                "Side floating box checkpoint 2 before cherry": {
                    "id": 4,
                    "checkpoint": 2,
                    "fm_rules": "fk | dt",
                },
                "Checkpoint 3": {
                    "id": 5,
                    "checkpoint": 3,
                },
                "Floating box checkpoint 6": {
                    "id": 6,
                    "checkpoint": 6,
                    "fm_rules": "fk | dt",
                },
            },
            "Apple": {
                "Checkpoint 3": {
                    "id": 1,
                    "checkpoint": 3,
                },
                "Floating box checkpoint 4": {
                    "id": 2,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                },
                "Checkpoint 5": {
                    "id": 3,
                    "checkpoint": 5,
                },
                "Checkpoint 6": {
                    "id": 4,
                    "checkpoint": 6,
                },
            },
            "Melon": {
                "Floating box checkpoint 2": {
                    "id": 1,
                    "checkpoint": 2,
                    "fm_rules": "fk | dt",
                },
                "Floating box checkpoint 3": {
                    "id": 2,
                    "checkpoint": 3,
                    "fm_rules": "fk | dt",
                },
                "Floating box checkpoint 4 between ramps": {
                    "id": 3,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                },
                "Floating box checkpoint 4 after apple": {
                    "id": 4,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                },
                "Floating box checkpoint 5": {
                    "id": 5,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt",
                },
                "Floating box checkpoint 6": {
                    "id": 6,
                    "checkpoint": 6,
                    "fm_rules": "fk | dt",
                },
            },
            "Galaxian" :{
                "Melon Chest": {
                    "id": 7,
                    "checkpoint": 6,
                    "fm_rules": "fk | dt",
                },
            }
        },
        "Gashapons": {
            "Orange Chest": {
                "id": 16,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
            },
            "Strawberry Chest": {
                "id": 17,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 29,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
            },
            "Destroy Crates": {
                "id": 30,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
            },
            "Time Trial": {
                "id": 31,
                "checkpoint": 6,
            }
        }
    },
    "Pinky's Revenge": {
        "id": 12,
        "Checkpoints": {
            1: {},
        },
        "Clear": {
            "checkpoint": 1,
            "fm_rules": "bb&fk",
        },
        "Gold Medal": {
            "checkpoint": 1,
            "fm_rules": "bb&fk",
        },
        "Collectibles":{},
        "Gashapons": {},
        "Missions": {
            "Don't Die": {
                "id": 32,
                "checkpoint": 1,
                "fm_rules": "bb&fk",
            },
            "Time Trial": {
                "id": 33,
                "checkpoint": 1,
                "fm_rules": "bb&fk",
            }
        }
    },
    "Into the Volcano!": {
        "id": 13,
        "Checkpoints": {
            1: {},
            2: {},
            3: {},
            4: {
                "fm_rules": "rr",
                "am_rules": "f",
                "ag_rules": "fk",
            },
            5: {},
            6: {},
            7: {
                "fm_rules": "bb",
            },
            8: {},
        },
        "Clear": {
            "checkpoint": 8,
        },
        "Gold Medal": {
            "checkpoint": 8,
            "fm_rules": "fk | dt",
            "am_rules": "rr",
        },
        "Collectibles":{
            "Cherry": {
                "Left tiki": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Right tiki": {
                    "id": 2,
                    "checkpoint": 0,
                },
                "On waterfall 1": {
                    "id": 3,
                    "checkpoint": 2,
                },
                "On waterfall 2": {
                    "id": 4,
                    "checkpoint": 2,
                },
                "Across ramps": {
                    "id": 5,
                    "checkpoint": 3,
                    "fm_rules": "rr",
                    "am_rules": "bb | f",
                    "ag_rules": "NONE",
                },
                "Floating box above thin walkways": {
                    "id": 6,
                    "checkpoint": 4,
                    "fm_rules": "sbb&fk | sbb&dt",
                    "am_rules": "bb&fk | bb&dt",
                    "ag_rules": "bb",
                },
                "1 button": {
                    "id": 7,
                    "checkpoint": 5,
                    "fm_rules": "bb",
                },
                "Floating box by second stony": {
                    "id": 8,
                    "checkpoint": 7,
                    "fm_rules": "fk | dt | sbb",
                    "am_rules": "rr",
                    "ag_rules": "NONE",
                },
                "Floating box after end moving platforms": {
                    "id": 9,
                    "checkpoint": 8,
                    "fm_rules": "fk | dt",
                },
            },
            "Strawberry": {
                "Box behind start": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Floating box by pooka plant": {
                    "id": 2,
                    "checkpoint": 2,
                },
                "On waterfall": {
                    "id": 3,
                    "checkpoint": 2,
                },
                "Floating box by chrome ball": {
                    "id": 4,
                    "checkpoint": 6,
                    "fm_rules": "fk | dt | sbb",
                },
                "Floating box by second stony": {
                    "id": 5,
                    "checkpoint": 7,
                    "fm_rules": "fk | dt | sbb",
                    "am_rules": "rr",
                    "ag_rules": "NONE",
                },
            },
            "Orange": {
                "Big tiki": {
                    "id": 1,
                    "checkpoint": 5,
                    "fm_rules": "sbb",
                    "am_rules": "bb",
                },
                "2 button": {
                    "id": 2,
                    "checkpoint": 5,
                    "fm_rules": "bb",
                },
                "Floating box by first stony 1": {
                    "id": 3,
                    "checkpoint": 6,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb",
                },
                "Floating box by first stony 2": {
                    "id": 4,
                    "checkpoint": 6,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb",
                },
                "Floating box after first stony": {
                    "id": 5,
                    "checkpoint": 6,
                    "fm_rules": "bb",
                },
            },
            "Apple": {
                "Tilting platform": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Floating box above tilting platform": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "fk | bb&dt",
                },
                "Box by pooka plants": {
                    "id": 3,
                    "checkpoint": 3,
                },
                "Floating box above thin walkways": {
                    "id": 4,
                    "checkpoint": 4,
                    "fm_rules": "sbb&fk | sbb&dt",
                    "am_rules": "bb&fk | bb&dt",
                    "ag_rules": "bb",
                },
                "Box side platform thin walkways": {
                    "id": 5,
                    "checkpoint": 4,
                    "am_rules": "bb | fk | dt",
                    "ag_rules": "NONE",
                },
                "3 button": {
                    "id": 6,
                    "checkpoint": 5,
                    "fm_rules": "bb",
                },
                "Dot-chain": {
                    "id": 7,
                    "checkpoint": 5,
                    "fm_rules": "bb",
                },
            },
            "Melon": {
                "Box high ledge": {
                    "id": 1,
                    "checkpoint": 1,
                    "fm_rules": "sbb",
                },
                "Box on side platform stony room": {
                    "id": 2,
                    "checkpoint": 6,
                    "fm_rules": "fk | sbb&dt&f",
                    "am_rules": "sbb | rr | dt"
                },
                "Floating box after second stony": {
                    "id": 3,
                    "checkpoint": 7,
                    "fm_rules": "fk | dt",
                },
                "Floating box last hallway": {
                    "id": 4,
                    "checkpoint": 8,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb",
                    "ag_rules": "NONE",
                },
                "By end ledge": {
                    "id": 5,
                    "checkpoint": 8,
                },
            },
            "Galaxian" :{
                "Second stony room": {
                    "id": 8,
                    "checkpoint": 7,
                },
            }
        },
        "Gashapons": {
            "Strawberry Chest": {
                "id": 18,
                "checkpoint": 7,
                "fm_rules": "fk | dt | sbb",
            },
            "Melon Chest": {
                "id": 19,
                "checkpoint": 8,
                "fm_rules": "sbb&fk | sbb&dt&f",
                "am_rules": "sbb&dt",
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 34,
                "checkpoint": 8,
                "fm_rules": "sbb&fk | sbb&dt&f",
                "am_rules": "sbb&dt",
            },
            "Never hang off an edge": { #Should maybe change to mention only in that one room.
                "id": 35,
                "checkpoint": 8,
            },
            "Time Trial": {
                "id": 36,
                "checkpoint": 8,
            }
        }
    },
    "Volcanic Panic": {
        "id": 14,
        "Checkpoints": {
            1: {},
            2: {},
            3: {
                "fm_rules": "rr",
                "am_rules": "fk&f | sbb&f",
            },
            4: {},
            5: {
                "fm_rules": "bb",
            },
            6: {},
            7: {},
            8: {},
            9: {},
            10: {},
            11: {
                "ag_rules": "bb",
            },
        },
        "Clear": {
            "checkpoint": 11,
        },
        "Gold Medal": {
            "checkpoint": 11,
        },
        "Collectibles":{
            "Cherry": {
                "Start floating box": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | fk | dt",
                    "am_rules": "rr",
                },
                "Floating box first hallway": {
                    "id": 2,
                    "checkpoint": 3,
                    "fm_rules": "fk | dt"
                },
                "Dot-chain": {
                    "id": 3,
                    "checkpoint": 4,
                    "fm_rules": "bb",
                },
                "Floating box second hallway": {
                    "id": 4,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt",
                    "am_rules": "NONE",
                },
                "RGB second hallway": {
                    "id": 5,
                    "checkpoint": 5,
                },
                "Floating box geyser room": {
                    "id": 6,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt",
                    "am_rules": "NONE",
                },
            },
            "Strawberry": {
                "Floating box by stony 1": {
                    "id": 1,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb&f",
                },
                "Floating box by stony 2": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt",
                },
                "On geyser": {
                    "id": 3,
                    "checkpoint": 6,
                },
                "On rail third hallway 1": {
                    "id": 4,
                    "checkpoint": 9,
                },
                "On rail third hallway 2": {
                    "id": 5,
                    "checkpoint": 10,
                },
            },
            "Orange": {
                "On slope": {
                    "id": 1,
                    "checkpoint": 1,
                },
                "Over ramp": {
                    "id": 2,
                    "checkpoint": 2,
                    "fm_rules": "rr",
                    "am_rules": "NONE",
                },
                "Floating box first hallway 1": {
                    "id": 3,
                    "checkpoint": 3,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb&f",
                },
                "Floating box first hallway 2": {
                    "id": 4,
                    "checkpoint": 3,
                    "fm_rules": "fk | dt",
                },
            },
            "Apple": {
                "Start floating box": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | fk | dt",
                    "ag_rules": "rr",
                },
                "Over ramp third hallway": {
                    "id": 2,
                    "checkpoint": 8,
                },
                "On rail third hallway 1": {
                    "id": 3,
                    "checkpoint": 9,
                },
                "On rail third hallway 2": {
                    "id": 4,
                    "checkpoint": 9,
                },
                "On rail third hallway 3": {
                    "id": 5,
                    "checkpoint": 10,
                },
            },
            "Melon": {
                "First stony": {
                    "id": 1,
                    "checkpoint": 1,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "First hallway cavern lone platform": {
                    "id": 2,
                    "checkpoint": 3,
                    "fm_rules": "sbb | f",
                },
                "On geyser": {
                    "id": 3,
                    "checkpoint": 6,
                },
                "Second stony": {
                    "id": 4,
                    "checkpoint": 7,
                },
                "On rail third hallway": {
                    "id": 5,
                    "checkpoint": 10,
                },
                "Floating box rising lava room": {
                    "id": 6,
                    "checkpoint": 11,
                    "fm_rules": "fk | dt",
                },
                "Floating box by goal": {
                    "id": 7,
                    "checkpoint": 11,
                },
            },
            "Galaxian" :{
                "Apple Chest": {
                    "id": 9,
                    "checkpoint": 10,
                },
            }
        },
        "Gashapons": {
            "Cherry Chest": {
                "id": 20,
                "checkpoint": 7,
                "fm_rules": "fk | dt",
            },
            "Melon Chest": {
                "id": 21,
                "checkpoint": 11,
                "fm_rules": "sbb&fk | sbb&dt | fk&f | dt&f",
                "am_rules": "fk",
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 37,
                "checkpoint": 11,
                "fm_rules": "sbb&fk | sbb&dt | fk&f",
                "am_rules": "fk",
                "ag_rules": ""
            },
            "Defeat Enemies": {
                "id": 38,
                "checkpoint": 11,
                "fm_rules": "dt",
                "am_rules": "NONE",
            },
            "Time Trial": {
                "id": 39,
                "checkpoint": 11,
            }
        }
    },
    "Magma Opus": {
        "id": 15,
        "Checkpoints": {
            1: {},
            2: {},
            3: {
                "fm_rules": "sbb",
                "am_rules": "bb&fk",
            },
            4: {},
            5: {},
            6: {},
            7: {},
            8: {},
            9: {},
        },
        "Clear": {
            "checkpoint": 9,
        },
        "Gold Medal": {
            "checkpoint": 9,
        },
        "Collectibles":{
            "Cherry": {
                "Floating box above bridge": {
                    "id": 1,
                    "checkpoint": 1,
                    "fm_rules": "bb | fk",
                },
                "On rock rising lava room": {
                    "id": 2,
                    "checkpoint": 2,
                },
                "By Neander-Pacs": {
                    "id": 3,
                    "checkpoint": 3,
                },
                "Rising/lowering platforms before ghosts": {
                    "id": 4,
                    "checkpoint": 3,
                },
                "Floating box second rolling pillar 1": {
                    "id": 5,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                },
                "Floating box second rolling pillar 2": {
                    "id": 6,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                    "am_rules": "rr",
                },
                "Floating box second rolling pillar 3": {
                    "id": 7,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                },
                "Stony after second rolling pillar": {
                    "id": 8,
                    "checkpoint": 5,
                },
            },
            "Strawberry": {
                "Box behind start": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Floating box start": {
                    "id": 2,
                    "checkpoint": 0,
                    "fm_rules": "fk | dt"
                },
                "Higher stony": {
                    "id": 3,
                    "checkpoint": 2,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Floating box second rolling pillar": {
                    "id": 4,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                    "am_rules": "rr",
                },
                "Above fan 1": {
                    "id": 5,
                    "checkpoint": 7,
                },
                "Above fan 2": {
                    "id": 6,
                    "checkpoint": 7,
                },
            },
            "Orange": {
                "Box behind start": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Floating box start": {
                    "id": 2,
                    "checkpoint": 0,
                    "fm_rules": "fk | dt",
                },
                "Lower stony": {
                    "id": 3,
                    "checkpoint": 2,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Floating box rising lava room": {
                    "id": 4,
                    "checkpoint": 2,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "High rock rising lava room": {
                    "id": 5,
                    "checkpoint": 2,
                    "fm_rules": "sbb",
                    "am_rules": "bb",
                },
            },
            "Apple": {
                "Floating box rising lava room": {
                    "id": 1,
                    "checkpoint": 2,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Rising/lowering platform hallway": {
                    "id": 2,
                    "checkpoint": 6,
                },
                "Floating box rising/lowering platform hallway": {
                    "id": 3,
                    "checkpoint": 6,
                    "fm_rules": "fk | dt",
                },
                "On slide 1": {
                    "id": 4,
                    "checkpoint": 8,
                },
                "On slide 2": {
                    "id": 5,
                    "checkpoint": 9,
                },
            },
            "Melon": {
                "Floating box start": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | fk | dt",
                    "am_rules": "rr",
                },
                "High rock rising lava room": {
                    "id": 2,
                    "checkpoint": 2,
                    "fm_rules": "sbb",
                    "am_rules": "bb",
                },
                "Rising/lowering platform hallway": {
                    "id": 3,
                    "checkpoint": 6,
                },
                "Box high in fan room": {
                    "id": 4,
                    "checkpoint": 7,
                },
                "On slide": {
                    "id": 5,
                    "checkpoint": 8,
                },
            },
            "Galaxian" :{
                "Cherry Chest": {
                    "id": 10,
                    "fm_rules": "fk | dt",
                },
            }
        },
        "Gashapons": {
            "Strawberry Chest": {
                "id": 22,
                "checkpoint": 9,
                "fm_rules": "fk | dt",
            },
            "Melon Chest": {
                "id": 23,
                "checkpoint": 9,
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 40,
                "checkpoint": 9,
                "fm_rules": "fk | dt",
            },
            "Never fall down a slope": {
                "id": 41,
                "checkpoint": 9,
            },
            "Time Trial": {
                "id": 42,
                "checkpoint": 9,
            }
        }
    },
    "Blinky in the Caldera": {
        "id": 16,
        "Checkpoints": {},
        "Clear": {
            "fm_rules": "bb",
        },
        "Gold Medal": {
            "fm_rules": "bb&rr",
            "am_rules": "bb",
        },
        "Collectibles": {},
        "Gashapons": {},
        "Missions": {
            "Don't Die": {
                "id": 43,
                "fm_rules": "bb",
            },
            "Time Trial": {
                "id": 44,
                "fm_rules": "bb",
            }
        }
    },
    "Scuba Duba": {
        "id": 17,
        "Checkpoints": {
            1: {},
            2: {},
            3: {
                "fm_rules": "dk",
            },
            4: {},
            5: {},
        },
        "Clear": {
            "checkpoint": 5,
        },
        "Gold Medal": {
            "checkpoint": 5,
        },
        "Collectibles":{
            "Cherry": {
                "Box behind start": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "dk | fk | dt",
                },
                "Arch at start": {
                    "id": 2,
                    "checkpoint": 0,
                },
                "Small cave": {
                    "id": 3,
                    "checkpoint": 1,
                },
                "On small rock": {
                    "id": 4,
                    "checkpoint": 1,
                },
                "On ledge": {
                    "id": 5,
                    "checkpoint": 1,
                },
                "Box on rock": {
                    "id": 6,
                    "checkpoint": 1,
                    "fm_rules": "dk | fk | dt",
                },
            },
            "Strawberry": {
                "Pac-dots by fish 1": {
                    "id": 1,
                    "checkpoint": 1,
                },
                "Pac-dots by fish 2": {
                    "id": 2,
                    "checkpoint": 1,
                },
                "Ledge near ghosts": {
                    "id": 3,
                    "checkpoint": 3,
                },
                "In tunnel": {
                    "id": 4,
                    "checkpoint": 3,
                },
            },
            "Orange": {
                "Small cave": {
                    "id": 1,
                    "checkpoint": 1,
                },
                "Hole by ship": {
                    "id": 2,
                    "checkpoint": 4,
                },
                "By ship": {
                    "id": 3,
                    "checkpoint": 4,
                },
            },
            "Apple": {
                "Jet stream by gate": {
                    "id": 1,
                    "checkpoint": 2,
                },
                "In tunnel": {
                    "id": 2,
                    "checkpoint": 2,
                    "fm_rules": "dk",
                },
                "On ledge by jellyfish": {
                    "id": 3,
                    "checkpoint": 4,
                },
                "Jet stream by jellyfish": {
                    "id": 4,
                    "checkpoint": 4,
                },
                "Hole by ship": {
                    "id": 5,
                    "checkpoint": 4,
                },
            },
            "Melon": {
                "In tunnel": {
                    "id": 1,
                    "checkpoint": 3,
                },
                "Jet stream by jellyfish": {
                    "id": 2,
                    "checkpoint": 4,
                },
                "Arch by ship": {
                    "id": 3,
                    "checkpoint": 4,
                },
                "Box on ship": {
                    "id": 4,
                    "checkpoint": 4,
                },
                "Jet stream tunnel": {
                    "id": 5,
                    "checkpoint": 4,
                },
            },
            "Galaxian" :{
                "Apple Chest": {
                    "id": 11,
                    "checkpoint": 4,
                },
            }
        },
        "Gashapons": {
            "Strawberry Chest": {
                "id": 24,
                "checkpoint": 4,
            },
            "Melon Chest": {
                "id": 25,
                "checkpoint": 5,
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 45,
                "checkpoint": 5,
            },
            "Destroy Crates": {
                "id": 46,
                "checkpoint": 5,
            },
            "Time Trial": {
                "id": 47,
                "checkpoint": 5,
            }
        }
    },
    "Shark Attack": {
        "id": 18,
        "Checkpoints": {
            1: {},
            2: {
                "fm_rules": "dk | fk",
            },
            3: {},
            4: {},
            5: {},
            6: {},
            7: {},
        },
        "Clear": {
            "fm_rules": "fk | dk",
        },
        "Gold Medal": {
            "checkpoint": 7,
        },
        "Collectibles":{
            "Cherry": {
                "First wild shark": {
                    "id": 1,
                    "checkpoint": 1,
                },
                "Before first ghosts": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "dk | fk",
                },
                "Box in circle room": {
                    "id": 3,
                    "checkpoint": 3,
                },
                "Final room": {
                    "id": 4,
                    "checkpoint": 7,
                },
            },
            "Strawberry": {
                "Pipe before jellyfish 1": {
                    "id": 1,
                    "checkpoint": 3,
                },
                "Pipe before jellyfish 2": {
                    "id": 2,
                    "checkpoint": 3,
                },
                "In jellyfish": {
                    "id": 3,
                    "checkpoint": 4,
                },
                "Dark shark room": {
                    "id": 4,
                    "checkpoint": 5,
                },
            },
            "Orange": {
                "Ledge at start": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Box by first wild shark": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "dk | fk | dt",
                },
                "Circle room 1": {
                    "id": 3,
                    "checkpoint": 3,
                },
                "Circle room 2": {
                    "id": 4,
                    "checkpoint": 3,
                },
                "Wild shark hallway": {
                    "id": 5,
                    "checkpoint": 3,
                },
            },
            "Apple": {
                "Start": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Box by first wild shark": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "dk | fk | dt",
                },
                "Box by first ghosts": {
                    "id": 3,
                    "checkpoint": 2,
                },
            },
            "Melon": {
                "In jellyfish": {
                    "id": 1,
                    "checkpoint": 4,
                },
                "Box by jellyfish": {
                    "id": 2,
                    "checkpoint": 4,
                },
                "Dark shark room": {
                    "id": 3,
                    "checkpoint": 5,
                },
                "Box final room by pipes": {
                    "id": 4,
                    "checkpoint": 7,
                },
                "Box final room by stalagmites": {
                    "id": 5,
                    "checkpoint": 7,
                },
            },
            "Galaxian" :{
                "Orange Chest": {
                    "id": 12,
                    "checkpoint": 3,
                },
            }
        },
        "Gashapons": {
            "Strawberry Chest": {
                "id": 26,
                "checkpoint": 5,
            },
            "Melon Chest": {
                "id": 27,
                "checkpoint": 7,
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 48,
                "checkpoint": 7,
            },
            "Never get caught by the Wild Shark": {
                "id": 49,
                "checkpoint": 7,
            },
            "Time Trial": {
                "id": 50,
                "checkpoint": 7,
            }
        }
    },
    "Yellow Pac-Marine": {
        "id": 19,
        "Checkpoints": {
            1: {},
            2: {},
            3: {},
            4: {},
        },
        "Clear": {},
        "Gold Medal": {},
        "Collectibles":{
            "Cherry": {
                "Checkpoint 0 between bombs": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Checkpoint 1": {
                    "id": 2,
                    "checkpoint": 1,
                },
                "Checkpoint 4": {
                    "id": 3,
                    "checkpoint": 4,
                },
            },
            "Strawberry": {
                "Checkpoint 1 before power bomb": {
                    "id": 1,
                    "checkpoint": 1,
                },
                "Checkpoint 1 quad ghost waves": {
                    "id": 2,
                    "checkpoint": 1,
                },
                "Checkpoint 2 between walls": {
                    "id": 3,
                    "checkpoint": 2,
                },
            },
            "Orange": {
                "Checkpoint 0 between bombs": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Checkpoint 0 below pipe": {
                    "id": 2,
                    "checkpoint": 0,
                },
                "Checkpoint 4": {
                    "id": 3,
                    "checkpoint": 4,
                },
            },
            "Apple": {
                "Checkpoint 0 above pipe": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Checkpoint 2 between walls": {
                    "id": 2,
                    "checkpoint": 2,
                },
                "Checkpoint 3 fans": {
                    "id": 3,
                    "checkpoint": 3,
                },
                "Checkpoint 4": {
                    "id": 4,
                    "checkpoint": 4,
                },
            },
            "Melon": {
                "Checkpoint 1 far right": {
                    "id": 1,
                    "checkpoint": 1,
                },
                "Checkpoint 1 after power bomb": {
                    "id": 2,
                    "checkpoint": 1,
                },
                "Look, I don't know what you expected with these location names. 'OH! It's the fruit that's near this object after x ghost ships before this thing and after that thing!' NO. THAT'S DUMB. THESE LOCATIONS ARE DUMB. YELLOW PAC-MARINE IS DUMB. IT'S BETTER THAN THE ORIGINAL BUT STILL. Enjoy your item, I hope it's useful.": {
                    "id": 3,
                    "checkpoint": 4,
                },
            },
            "Galaxian" : {}
        },
        "Gashapons": {
            "Purple": {
                "id": 28,
            },
            "Red": {
                "id": 29,
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 51,
            },
            "Defeat Enemies": {
                "id": 52,
            },
            "Don't Die": {
                "id": 53,
            }
        }
    },
    "Whale on a Sub": {
        "id": 20,
        "Checkpoints": {},
        "Clear": {},
        "Gold Medal": {},
        "Collectibles": {},
        "Gashapons": {},
        "Missions": {
            "Don't Die": {
                "id": 54,
            },
            "Time Trial": {
                "id": 55,
            }
        }
    },
    "Haunted Boardwalk": {
        "id": 21,
        "Checkpoints": {
            1: {},
            2: {},
            3: {},
            4: {},
            5: {},
            6: {},
        },
        "Clear": {
            "checkpoint": 6,
        },
        "Gold Medal": {
            "checkpoint": 6,
        },
        "Collectibles":{
            "Cherry": {
                "Floating box after start bats": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "sbb | fk | dt",
                },
                "Floating box first rails": {
                    "id": 2,
                    "checkpoint": 0,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb&f",
                    "ag_rules": "sbb",
                },
                "Floating box spiked bars": {
                    "id": 3,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb",
                },
            },
            "Strawberry": {
                "Floating box winding rail": {
                    "id": 1,
                    "checkpoint": 3,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb&f",
                    "ag_rules": "sbb",
                },
                "Floating box after corkscrew": {
                    "id": 2,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb",
                },
                "Triple rails": {
                    "id": 3,
                    "checkpoint": 6,
                },
            },
            "Orange": {
                "Floating box rails with bats": {
                    "id": 1,
                    "checkpoint": 1,
                    "fm_rules": "sbb | fk | dt",
                },
            },
            "Apple": {
                "On rail by bats": {
                    "id": 1,
                    "checkpoint": 1,
                },
                "Near beetles": {
                    "id": 2,
                    "checkpoint": 2,
                },
                "Floating box winding rail": {
                    "id": 3,
                    "checkpoint": 3,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb&f",
                    "ag_rules": "sbb",
                },
                "Corkscrew": {
                    "id": 4,
                    "checkpoint": 4,
                },
                "Floating box triple rails after corkscrew": {
                    "id": 5,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb&f",
                    "ag_rules": "sbb",
                },
                "Floating box before final ramp": {
                    "id": 6,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb&f",
                    "ag_rules": "sbb",
                },
                "Before end slanted platforms": {
                    "id": 7,
                    "checkpoint": 6,
                },
                "Floating box end triple rails": {
                    "id": 8,
                    "checkpoint": 6,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb&f",
                    "ag_rules": "sbb",
                },
            },
            "Melon": {
                "Near beetles": {
                    "id": 1,
                    "checkpoint": 2,
                },
                "Floating box winding rail": {
                    "id": 2,
                    "checkpoint": 3,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb&f",
                    "ag_rules": "sbb",
                },
                "Floating box spiked bars": {
                    "id": 3,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb",
                },
                "Triple rails": {
                    "id": 4,
                    "checkpoint": 6,
                },
            },
            "Galaxian" :{
                "Strawberry Chest": {
                    "id": 13,
                    "checkpoint": 6,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb&f",
                    "ag_rules": "sbb"
                }
            }
        },
        "Gashapons": {
            "Apple Chest": {
                "id": 30,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
                "am_rules": "sbb&f",
                "ag_rules": "sbb"
            },
            "Melon Chest": {
                "id": 31,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
                "am_rules": "sbb&f",
                "ag_rules": "sbb"
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 56,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
                "am_rules": "sbb&f",
                "ag_rules": "sbb"
            },
            "Score 11,000": {
                "id": 57,
                "checkpoint": 6,
                "fm_rules": "fk&ms&as | fk&ms&ss | dt&ms&as | dt&ms&ss",
                "am_rules": "sbb&f&ms&as | sbb&f&ms&ss",
                "ag_rules": "sbb&ms&as | sbb&ms&ss"
            },
            "Time Trial": {
                "id": 58,
                "checkpoint": 6,
            }
        }
    },
    "Night Crawling": {
        "id": 22,
        "Checkpoints": {
            1: {},
            2: {
                "fm_rules": "bb",
                "am_rules": "rr",
            },
            3: {},
            4: {},
            5: {
                "fm_rules": "bb",
            },
            6: {
                "fm_rules": "rr",
                "am_rules": "dt",
            },
            7: {},
            8: {},
            9: {},
        },
        "Clear": {
            "checkpoint": 9,
        },
        "Gold Medal": {
            "checkpoint": 9,
        },
        "Collectibles": {
            "Cherry": {
                "Floating box bridge before start": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | fk | dt",
                },
                "On block spike": {
                    "id": 2,
                    "checkpoint": 2,
                },
                "Floating box by rising platforms": {
                    "id": 3,
                    "checkpoint": 2,
                    "fm_rules": "rr | fk | dt | f",
                    "am_rules": "NONE",
                },
                "Box below ramp": {
                    "id": 4,
                    "checkpoint": 5,
                },
            },
            "Strawberry": {
                "Floating box after maze 1": {
                    "id": 1,
                    "checkpoint": 2,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb | rr",
                },
                "Maze 2": {
                    "id": 2,
                    "checkpoint": 4,
                    "fm_rules": "bb",
                },
                "Box near button above log swings": {
                    "id": 3,
                    "checkpoint": 5,
                    "fm_rules": "bb",
                },
                "Floating box before maze 3 1": {
                    "id": 4,
                    "checkpoint": 5,
                    "fm_rules": "rr&fk | rr&dt",
                    "am_rules": "rr | dt",
                },
                "Floating box before maze 3 2": {
                    "id": 5,
                    "checkpoint": 5,
                    "fm_rules": "rr&fk | rr&dt",
                    "am_rules": "rr | dt",
                },
            },
            "Orange": {
                "Box below rising platforms": {
                    "id": 1,
                    "checkpoint": 2,
                },
                "Maze 2": {
                    "id": 2,
                    "checkpoint": 4,
                    "fm_rules": "bb",
                },
                "High rail": {
                    "id": 3,
                    "checkpoint": 8,
                },
                "Box lower ledge by spiders": {
                    "id": 4,
                    "checkpoint": 8,
                },
                "Dot-chain": {
                    "id": 5,
                    "checkpoint": 8,
                },
            },
            "Apple": {
                "Floating box after maze 1": {
                    "id": 1,
                    "checkpoint": 2,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb | rr",
                },
                "Gap by rising platforms": {
                    "id": 2,
                    "checkpoint": 2,
                },
                "Box below second ghosts": {
                    "id": 3,
                    "checkpoint": 5,
                },
                "Rail after maze 3": {
                    "id": 4,
                    "checkpoint": 8,
                },
                "Lone platform": {
                    "id": 5,
                    "checkpoint": 8,
                },
            },
            "Melon": {
                "Ledge at start": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb",
                },
                "Floating box above rising platforms": {
                    "id": 2,
                    "checkpoint": 2,
                    "fm_rules": "fk | dt",
                },
                "Tall platform before maze 2": {
                    "id": 3,
                    "checkpoint": 3,
                    "fm_rules": "sbb",
                    "am_rules": "fk | dt | f",
                },
                "Box below ramp": {
                    "id": 4,
                    "checkpoint": 5,
                },
                "Maze 3": {
                    "id": 5,
                    "checkpoint": 6,
                },
                "Ledge near goal": {
                    "id": 6,
                    "checkpoint": 9,
                },
            },
            "Galaxian": {}
        },
        "Gashapons": {
            "Melon Chest": {
                "id": 32,
                "checkpoint": 9,
                "fm_rules": "sbb&fk | sbb&dt",
                "am_rules": "fk | f | dt",
            },
            "Strawberry Chest": {
                "id": 33,
                "checkpoint": 8,
                "fm_rules": "fk | dt",
                "am_rules": "sbb",
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 59,
                "checkpoint": 9,
                "fm_rules": "sbb&fk | sbb&dt",
                "am_rules": "dt | fk | f",
            },
            "Destroy Crates": {
                "id": 60,
                "checkpoint": 9,
                "fm_rules": "sbb&fk | sbb&dt",
                "am_rules": "dt | fk",
            },
            "Time Trial": {
                "id": 61,
                "checkpoint": 9,
            }
        }
    },
    "Ghost Bayou": {
        "id": 23,
        "Checkpoints": {
            1: {},
            2: {},
            3: {},
            4: {
                "fm_rules": "bb",
            },
            5: {},
            6: {},
            7: {},
            8: {},
            9: {},
            10: {
                "fm_rules": "rr | f",
                "am_rules": "fk | dt | sbb",
            },
            11: {},
            12: {},
            13: {
                "fm_rules": "rr",
                "am_rules": "dt",
            },
        },
        "Clear": {
            "checkpoint": 13,
        },
        "Gold Medal": {
            "checkpoint": 13,
        },
        "Collectibles":{
            "Cherry": {
                "Start slide": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Floating box rotating platforms after ghosts": {
                    "id": 2,
                    "checkpoint": 4,
                },
                "Button on mid rotating platforms": {
                    "id": 3,
                    "checkpoint": 5,
                },
                "Floating box after B-Doings": {
                    "id": 4,
                    "checkpoint": 6,
                },
                "Button late rotating platforms": {
                    "id": 5,
                    "checkpoint": 10,
                },
            },
            "Strawberry": {
                "Start slide": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Floating box above sinking log": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt",
                },
                "Early button": {
                    "id": 3,
                    "checkpoint": 1,
                    "fm_rules": "bb",
                },
                "Rolling and swinging logs": {
                    "id": 4,
                    "checkpoint": 5,
                },
                "Button late rotating platforms": {
                    "id": 5,
                    "checkpoint": 10,
                },
            },
            "Orange": {
                "Start slide": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Box early side path": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Box spiral side path": {
                    "id": 3,
                    "checkpoint": 2,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Floating box before first ghosts": {
                    "id": 4,
                    "checkpoint": 2,
                    "fm_rules": "bb | fk | dt",
                },
                "Floating box split path": {
                    "id": 5,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb | rr",
                },
                "Button on mid rotating platforms": {
                    "id": 6,
                    "checkpoint": 5,
                },
            },
            "Apple": {
                "Floating box early side path with button": {
                    "id": 1,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt",
                },
                "Floating box split path rotating platforms": {
                    "id": 2,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb | rr",
                },
                "Rolling and swinging logs": {
                    "id": 3,
                    "checkpoint": 5,
                },
                "Floating box before second ghosts": {
                    "id": 4,
                    "checkpoint": 7,
                },
                "Small log after second ghosts": {
                    "id": 5,
                    "checkpoint": 8,
                },
                "Button late rotating platforms": {
                    "id": 6,
                    "checkpoint": 10,
                },
            },
            "Melon": {
                "Floating box after slide": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb",
                },
                "Box rolling log side path": {
                    "id": 2,
                    "checkpoint": 4,
                    "fm_rules": "sbb&f",
                    "am_rules": "sbb&fk | fk&f | dt",
                },
                "Floating box after rolling logs": {
                    "id": 3,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb | rr",
                },
                "Small log after ramp": {
                    "id": 4,
                    "checkpoint": 9,
                    "fm_rules": "rr | f",
                    "am_rules": "fk | dt | sbb",
                },
            },
            "Galaxian" :{
                "Orange Chest": {
                    "id": 14,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt",
                },
            }
        },
        "Gashapons": {
            "Apple Chest": {
                "id": 34,
                "checkpoint": 12,
                "fm_rules": "fk | dt",
                "am_rules": "sbb",
            },
            "Melon Chest": {
                "id": 35,
                "checkpoint": 13,
                "fm_rules": "sbb&fk&f | sbb&dt&f",
                "am_rules": "dt | fk",
                "ag_rules": ""
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 62,
                "checkpoint": 13,
                "fm_rules": "sbb&fk&f | sbb&dt&f",
                "am_rules": "fk",
                "ag_rules": "dt"
            },
            "Defeat Enemies": {
                "id": 63,
                "checkpoint": 13,
                "fm_rules": "fk | dt",
                "am_rules": "sbb",
            },
            "Time Trial": {
                "id": 64,
                "checkpoint": 13,
            }
        }
    },
    "Spooky": {
        "id": 24,
        "Checkpoints": {},
        "Clear": {
            "fm_rules": "sbb&fk&rr | sbb&dt&rr",
        },
        "Gold Medal": {
            "fm_rules": "sbb&fk&rr | sbb&dt&rr",
        },
        "Collectibles": {},
        "Gashapons": {},
        "Missions": {
            "Don't Die": {
                "id": 65,
                "fm_rules": "sbb&fk&rr | sbb&dt&rr",
            },
            "Time Trial": {
                "id": 66,
                "fm_rules": "sbb&fk&rr | sbb&dt&rr",
            }
        }
    },
    "Deadly Poisonous Meadows": {
        "id": 25,
        "Checkpoints": {
            1: {},
            2: {
                "fm_rules": "bb",
                "am_rules": "rr",
            },
            3: {},
            4: {
                "fm_rules": "rr",
                "am_rules": "NONE",
            },
            5: {},
            6: {},
        },
        "Clear": {
            "checkpoint": 6,
        },
        "Gold Medal": {
            "checkpoint": 6,
        },
        "Collectibles": {
            "Cherry": {
                "Above rock by first ghosts": {
                    "id": 1,
                    "checkpoint": 2,
                },
                "Dots around trap": {
                    "id": 2,
                    "checkpoint": 2,
                },
                "Floating box pond": {
                    "id": 3,
                    "checkpoint": 3,
                    "fm_rules": "rr | fk | dt",
                    "am_rules": "NONE",
                },
                "Floating box start of lake": {
                    "id": 4,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                    "am_rules": "rr",
                },
                "Floating box lake": {
                    "id": 5,
                    "checkpoint": 5,
                    "fm_rules": "sbb | fk | dt",
                },
            },
            "Strawberry": {
                "Box on ledge": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Above rock by first ghosts": {
                    "id": 2,
                    "checkpoint": 2,
                },
                "Floating box above mid barrels": {
                    "id": 3,
                    "checkpoint": 3,
                    "fm_rules": "fk | dt | rr",
                    "am_rules": "NONE",
                },
                "Floating box pond": {
                    "id": 4,
                    "checkpoint": 3,
                    "fm_rules": "rr",
                    "am_rules": "NONE"
                },
                "Floating box lake": {
                    "id": 5,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                    "am_rules": "rr",
                },
                "Floating box end lake": {
                    "id": 6,
                    "checkpoint": 6,
                    "am_rules": "sbb | rr | fk | dt",
                },
            },
            "Orange": {
                "Box across crevice": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "On tree by button": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "bb | rr",
                },
                "Above rock by first ghosts": {
                    "id": 3,
                    "checkpoint": 2,
                },
                "In rock": {
                    "id": 4,
                    "checkpoint": 2,
                    "fm_rules": "sbb | fk | dt | rr",
                },
                "Dots around trap": {
                    "id": 5,
                    "checkpoint": 2,
                },
            },
            "Apple": {
                "Box behind start": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Floating box before early barrels": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb | rr",
                },
                "Floating box early barrels": {
                    "id": 3,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb&f | rr",
                },
                "On tree by button": {
                    "id": 4,
                    "checkpoint": 1,
                    "fm_rules": "bb | rr",
                },
            },
            "Melon": {
                "Start bear": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "rr | fk | dt",
                    "am_rules": "NONE",
                },
                "High ledge by ghosts": {
                    "id": 2,
                    "checkpoint": 2,
                    "fm_rules": "sbb",
                    "am_rules": "bb",
                },
                "Dots around trap": {
                    "id": 3,
                    "checkpoint": 2,
                },
                "High floating box pond": {
                    "id": 4,
                    "checkpoint": 3,
                    "fm_rules": "sbb&fk | sbb&dt",
                    "am_rules": "NONE",
                },
                "Floating box barrel slopes": {
                    "id": 5,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt",
                },
                "End bear": {
                    "id": 6,
                    "checkpoint": 6,
                },
            },
            "Galaxian": {}
        },
        "Gashapons": {
            "Apple Chest": {
                "id": 36,
                "checkpoint": 1,
                "fm_rules": "bb&fk | bb&dt | rr&fk | rr&dt",
                "am_rules": "sbb&f | rr",
            },
            "Orange Chest": {
                "id": 37,
                "checkpoint": 3,
                "fm_rules": "fk | dt | rr | sbb",
            },
            "Melon Chest": {
                "id": 38,
                "checkpoint": 6,
                "fm_rules": "sbb&fk | sbb&dt",
                "am_rules": "fk | dt",
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 67,
                "checkpoint": 6,
                "fm_rules": "sbb&fk | sbb&dt",
                "am_rules": "fk | dt",
                "ag_rules": ""
            },
            "Destroy Bear Traps": {
                "id": 68,
                "checkpoint": 6,
                "fm_rules": "fk | dt | sbb",
            },
            "Time Trial": {
                "id": 69,
                "checkpoint": 6,
            }
        }
    },
    "A Long Poisonous Tongue": {
        "id": 26,
        "Checkpoints": {},
        "Clear": {
            "fm_rules": "bb | rr | fk",
        },
        "Gold Medal": {
            "fm_rules": "bb | rr | fk",
        },
        "Collectibles": {},
        "Gashapons": {},
        "Missions": {
            "Don't Die": {
                "id": 70,
                "fm_rules": "bb | rr | fk",
            },
            "Time Trial": {
                "id": 71,
                "fm_rules": "bb | rr | fk",
            }
        }
    },
    "Harsh Harsh Winds": {
        "id": 27,
        "Checkpoints": {
            1: {},
            2: {
                "fm_rules": "bb&rr",
                "am_rules": "bb&f | sbb&fk",
            },
            3: {},
            4: {},
            5: {},
            6: {
                "fm_rules": "bb&rr",
                "am_rules": "bb&dt&f | sbb&fk&f | sbb&fk&dt"
            },
            7: {},
            8: {},
        },
        "Clear": {
            "checkpoint": 8,
        },
        "Gold Medal": {
            "checkpoint": 8,
        },
        "Collectibles": {
            "Cherry": {
                "Box behind start": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Short branch after angled B-Doings": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "bb&rr",
                    "am_rules": "bb&f | sbb&fk",
                },
                "Cherry above saws 1": {
                    "id": 3,
                    "checkpoint": 4,
                },
                "Cherry above saws 2": {
                    "id": 4,
                    "checkpoint": 4,
                },
                "Cherry above saws 3": {
                    "id": 5,
                    "checkpoint": 4,
                },
                "Cherry above saws 4": {
                    "id": 6,
                    "checkpoint": 4,
                },
                "Box on tree after moving platforms": {
                    "id": 7,
                    "checkpoint": 6,
                },
            },
            "Strawberry": {
                "Floating box third tree": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | rr | fk | dt"
                },
                "Hollow tree 1": {
                    "id": 2,
                    "checkpoint": 2,
                },
                "Hollow tree 2": {
                    "id": 3,
                    "checkpoint": 2,
                },
                "Box on tall tree": {
                    "id": 4,
                    "checkpoint": 3,
                    "am_rules": "sbb&fk&dt | bb&f",
                },
                "Rope slide": {
                    "id": 5,
                    "checkpoint": 3,
                },
                "By ghosts": {
                    "id": 6,
                    "checkpoint": 4,
                },
                "Moving platforms": {
                    "id": 7,
                    "checkpoint": 5,
                },
                "Floating box before chest": {
                    "id": 8,
                    "checkpoint": 6,
                    "fm_rules": "sbb | fk | dt",
                    "am_rules": "NONE",
                },
            },
            "Orange": {
                "Floating box after hollow tree": {
                    "id": 1,
                    "checkpoint": 3,
                },
                "Box by saws": {
                    "id": 2,
                    "checkpoint": 4,
                },
                "Moving platforms 1": {
                    "id": 3,
                    "checkpoint": 5,
                },
                "Moving platforms 2": {
                    "id": 4,
                    "checkpoint": 5,
                },
            },
            "Apple": {
                "Floating box first tree": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb&rr | sbb&f | fk | dt",
                },
                "Floating box second tree": {
                    "id": 2,
                    "checkpoint": 0,
                    "fm_rules": "sbb | rr | fk | dt",
                },
                "Box on second tree": {
                    "id": 3,
                    "checkpoint": 1,
                    "fm_rules": "bb&rr",
                    "am_rules": "bb&f | sbb&fk",
                },
            },
            "Melon": {
                "Box on lone tree": {
                    "id": 1,
                    "checkpoint": 2,
                },
                "Floating box above tall tree": {
                    "id": 2,
                    "checkpoint": 3,
                    "fm_rules": "sbb&fk | sbb&dt",
                    "am_rules": "sbb&fk&f | dt&f | sbb&fk&dt",
                },
                "Rope slide": {
                    "id": 3,
                    "checkpoint": 3,
                },
                "By ghosts": {
                    "id": 4,
                    "checkpoint": 4,
                },
                "Box by bats": {
                    "id": 5,
                    "checkpoint": 6,
                },
                "Floating box by bats": {
                    "id": 6,
                    "checkpoint": 6,
                },
                "Floating box before goal": {
                    "id": 7,
                    "checkpoint": 8,
                    "fm_rules": "fk | dt",
                    "am_rules": "NONE",
                },
            },
            "Galaxian": {}
        },
        "Gashapons": {
            "Strawberry Chest": {
                "id": 39,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
                "am_rules": "NONE",
            },
            "Orange Chest": {
                "id": 40,
                "checkpoint": 5,
                "am_rules": "dt&f | sbb&fk&f | sbb&fk&dt",
            },
            "Melon Chest": {
                "id": 41,
                "checkpoint": 8,
                "fm_rules": "sbb&fk | sbb&dt",
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 72,
                "checkpoint": 8,
                "fm_rules": "sbb&fk | sbb&dt",
            },
            "Score 20,000": {
                "id": 73,
                "fm_rules": "sbb&rr&fk&ms&ss | sbb&rr&dt&ms&ss | bb&rr&fk&ms&ss&cs | bb&rr&dt&ms&ss&cs | bb&rr&fk&ms&as&os&cs | bb&rr&dt&ms&as&os&cs | sbb&rr&fk&ms&os&cs | sbb&rr&dt&ms&os&cs | sbb&rr&fk&ms&os&as | sbb&rr&dt&ms&os&as",
                "am_rules": "sbb&fk&dt&ms&ss | sbb&fk&f&ms&ss | sbb&rr&ms&ss&cs | sbb&rr&ms&as&os&cs | sbb&fk&dt&ms&os&cs | sbb&fk&f&ms&os&cs | sbb&dt&f&ms&os&cs | sbb&fk&dt&ms&os&as | sbb&fk&f&ms&os&as | sbb&dt&f&ms&os&as | bb&dt&f&ms&ss&cs | bb&dt&f&ms&as&ss | bb&dt&f&ms&as&os&cs | bb&dt&f&ms&os&ss",
                "ag_rules": "sbb&rr&fk&ms&os | sbb&rr&dt&ms&os | sbb&fk&dt&ms&os | sbb&fk&f&ms&os | sbb&dt&f&ms&os"
            },
            "Time Trial": {
                "id": 74,
                "checkpoint": 8,
            },
        }
    },
    "Hunter of Darkness": {
        "id": 28,
        "Checkpoints": {},
        "Clear": {
            "fm_rules": "bb&fk",
            "am_rules": "sbb&dt",
        },
        "Gold Medal": {
            "fm_rules": "bb&fk",
            "am_rules": "sbb&dt",
        },
        "Collectibles": {},
        "Gashapons": {},
        "Missions": {
            "Don't Die": {
                "id": 75,
                "fm_rules": "bb&fk",
                "am_rules": "sbb&dt",
            },
            "Time Trial": {
                "id": 76,
                "fm_rules": "bb&fk",
                "am_rules": "sbb&dt",
            }
        }
    },
    "Pro Thunder Skater": {
        "id": 29,
        "Checkpoints": {
            1: {},
            2: {},
            3: {},
            4: {},
            5: {},
            6: {},
        },
        "Clear": {
            "checkpoint": 6,
        },
        "Gold Medal": {
            "checkpoint": 6,
            "fm_rules": "fk | dt",
        },
        "Collectibles": {
            "Cherry": {
                "Floating box checkpoint 1 after orange": {
                    "id": 1,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt",
                },
                "Floating box checkpoint 1 after strawberry": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt",
                },
                "Checkpoint 1 after orange": {
                    "id": 3,
                    "checkpoint": 1,
                },
                "Checkpoint 2": {
                    "id": 4,
                    "checkpoint": 2,
                },
                "Floating box checkpoint 4": {
                    "id": 5,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                },
            },
            "Strawberry": {
                "Checkpoint 1 before orange": {
                    "id": 1,
                    "checkpoint": 1,
                },
                "Checkpoint 1 after floating box": {
                    "id": 2,
                    "checkpoint": 1,
                },
                "Floating box checkpoint 1 after cherry": {
                    "id": 3,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt",
                },
                "Floating box checkpoint 4": {
                    "id": 4,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                },
                "Checkpoint 5": {
                    "id": 5,
                    "checkpoint": 5,
                },
                "Floating box checkpoint 5": {
                    "id": 6,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt",
                },
            },
            "Orange": {
                "Checkpoint 1": {
                    "id": 1,
                    "checkpoint": 1,
                },
                "Checkpoint 1 after floating box": {
                    "id": 2,
                    "checkpoint": 1,
                },
                "Side floating box checkpoint 2": {
                    "id": 3,
                    "checkpoint": 2,
                    "fm_rules": "fk | dt",
                },
                "Side floating box checkpoint 2 with cherry": {
                    "id": 4,
                    "checkpoint": 2,
                    "fm_rules": "fk | dt",
                },
                "Checkpoint 3": {
                    "id": 5,
                    "checkpoint": 3,
                },
                "Floating box checkpoint 6": {
                    "id": 6,
                    "checkpoint": 6,
                    "fm_rules": "fk | dt",
                },
            },
            "Apple": {
                "Checkpoint 3": {
                    "id": 1,
                    "checkpoint": 3,
                },
                "Checkpoint 4": {
                    "id": 2,
                    "checkpoint": 4,
                },
                "Checkpoint 5": {
                    "id": 3,
                    "checkpoint": 5,
                },
                "Checkpoint 6": {
                    "id": 4,
                    "checkpoint": 6,
                },
            },
            "Melon": {
                "Floating box checkpoint 2": {
                    "id": 1,
                    "checkpoint": 2,
                    "fm_rules": "fk | dt",
                },
                "Floating box checkpoint 3": {
                    "id": 2,
                    "checkpoint": 3,
                    "fm_rules": "fk | dt",
                },
                "Side floating box checkpoint 4": {
                    "id": 3,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                },
                "Floating box checkpoint 4": {
                    "id": 4,
                    "checkpoint": 4,
                    "fm_rules": "fk | dt",
                },
                "Floating box checkpoint 5": {
                    "id": 5,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt",
                },
                "Floating box checkpoint 6": {
                    "id": 6,
                    "checkpoint": 6,
                    "fm_rules": "fk | dt",
                },
            },
            "Galaxian": {}
        },
        "Gashapons": {
            "Strawberry Chest": {
                "id": 42,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
            },
            "Orange Chest": {
                "id": 43,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
            },
            "Melon Chest": {
                "id": 44,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 77,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
            },
            "Destroy Crates": {
                "id": 78,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
            },
            "Time Trial": {
                "id": 79,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
            }
        }
    },
    "Boom! Boom! Clap!": {
        "id": 30,
        "Checkpoints": {
            1: {},
        },
        "Clear": {
            "checkpoint": 1,
            "fm_rules": "bb&fk",
        },
        "Gold Medal": {
            "checkpoint": 1,
            "fm_rules": "bb&fk",
        },
        "Collectibles": {},
        "Gashapons": {},
        "Missions": {
            "Don't Die": {
                "id": 80,
                "checkpoint": 1,
                "fm_rules": "bb&fk",
            },
            "Time Trial": {
                "id": 81,
                "checkpoint": 1,
                "fm_rules": "bb&fk",
            }
        }
    },
    "Hot! Fire Trouble": {
        "id": 31,
        "Checkpoints": {
            1: {},
            2: {},
            3: {
                "fm_rules": "rr",
                "am_rules": "fk&f | sbb&f",
            },
            4: {},
            5: {
                "fm_rules": "bb",
            },
            6: {},
            7: {},
            8: {},
            9: {},
            10: {
                "ag_rules": "bb",
            },
        },
        "Clear": {
            "checkpoint": 10,
        },
        "Gold Medal": {
            "checkpoint": 10,
        },
        "Collectibles": {
            "Cherry": {
                "Behind start": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Floating box start": {
                    "id": 2,
                    "checkpoint": 0,
                    "fm_rules": "bb | fk | dt",
                },
                "Floating box by second stony": {
                    "id": 3,
                    "checkpoint": 3,
                    "fm_rules": "fk | dt",
                },
                "Dot-chain": {
                    "id": 4,
                    "checkpoint": 4,
                    "fm_rules": "bb",
                },
                "Floating box second hallway": {
                    "id": 5,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt",
                    "am_rules": "NONE",
                },
                "Floating box lava geyser room": {
                    "id": 6,
                    "checkpoint": 5,
                },
            },
            "Strawberry": {
                "Floating box first stony 1": {
                    "id": 1,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb&f",
                },
                "Floating box first stony 2": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt",
                },
                "First hallway lava": {
                    "id": 3,
                    "checkpoint": 3,
                },
                "Lava geyser": {
                    "id": 4,
                    "checkpoint": 5,
                },
                "Ledge hallway 1": {
                    "id": 5,
                    "checkpoint": 8,
                },
                "Ledge hallway 2": {
                    "id": 6,
                    "checkpoint": 9,
                },
                "Ledge hallway 3": {
                    "id": 7,
                    "checkpoint": 9,
                },
            },
            "Orange": {
                "Slide before stony": {
                    "id": 1,
                    "checkpoint": 1,
                },
                "Over ramp": {
                    "id": 2,
                    "checkpoint": 2,
                    "fm_rules": "rr",
                    "am_rules": "NONE",
                },
                "Floating box first hallway 1": {
                    "id": 3,
                    "checkpoint": 3,
                    "fm_rules": "fk | dt",
                },
                "Floating box first hallway 2": {
                    "id": 4,
                    "checkpoint": 3,
                    "fm_rules": "fk | dt",
                },
            },
            "Apple": {
                "Floating box start": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "bb | fk | dt",
                },
                "Rising/lowering platforms": {
                    "id": 2,
                    "checkpoint": 7,
                },
                "Ledge hallway 1": {
                    "id": 3,
                    "checkpoint": 8,
                },
                "Ledge hallway 2": {
                    "id": 4,
                    "checkpoint": 8,
                },
                "Ledge hallway 3": {
                    "id": 5,
                    "checkpoint": 9,
                },
            },
            "Melon": {
                "First stony": {
                    "id": 1,
                    "checkpoint": 1,
                    "fm_rules": "bb",
                },
                "Second stony": {
                    "id": 2,
                    "checkpoint": 3,
                },
                "Lava geyser": {
                    "id": 3,
                    "checkpoint": 5,
                },
                "Ledge hallway": {
                    "id": 4,
                    "checkpoint": 9,
                },
                "Floating box rising lava room 1": {
                    "id": 5,
                    "checkpoint": 10,
                    "fm_rules": "fk | dt",
                },
                "Floating box rising lava room 2": {
                    "id": 6,
                    "checkpoint": 10,
                    "fm_rules": "fk | dt",
                },
            },
            "Galaxian": {}
        },
        "Gashapons": {
            "Cherry Chest": {
                "id": 45,
                "checkpoint": 6,
                "fm_rules": "fk | dt",
            },
            "Apple Chest": {
                "id": 46,
                "checkpoint": 9,
                "fm_rules": "fk | dt",
            },
            "Melon Chest": {
                "id": 47,
                "checkpoint": 10,
                "fm_rules": "fk | dt",
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 82,
                "checkpoint": 10,
                "fm_rules": "fk | dt",
            },
            "Score 25,000": {
                "id": 83,
                "checkpoint": 10,
                "fm_rules": "bb&rr&fk&ms&as&ss | bb&rr&fk&ms&os&ss | bb&rr&fk&ms&os&as | bb&rr&dt&ms&as&cs | bb&rr&dt&ms&ss | bb&rr&dt&ms&os",
                "am_rules": "sbb&dt&f&ms&as&cs | bb&fk&f&ms&as&cs | sbb&dt&f&ms&ss | bb&fk&f&ms&ss | sbb&dt&f&ms&os | bb&fk&f&ms&os",
            },
            "Time Trial": {
                "id": 84,
                "checkpoint": 10,
            }
        }
    },
    "Burning-Hot Beats": {
        "id": 32,
        "Checkpoints": {},
        "Clear": {
            "fm_rules": "bb",
        },
        "Gold Medal": {
            "fm_rules": "bb&rr",
            "am_rules": "bb",
        },
        "Collectibles": {},
        "Gashapons": {},
        "Missions": {
            "Don't Die": {
                "id": 85,
                "fm_rules": "bb",
            },
            "Time Trial": {
                "id": 86,
                "fm_rules": "bb",
            }
        }
    },
    "Sharks Everywhere": {
        "id": 33,
        "Checkpoints": {
            1: {},
            2: {
                "fm_rules": "dk | fk",
            },
            3: {},
            4: {},
            5: {},
            6: {},
        },
        "Clear": {
            "checkpoint": 6,
        },
        "Gold Medal": {
            "checkpoint": 6,
        },
        "Collectibles": {
            "Cherry": {
                "By first wild shark": {
                    "id": 1,
                    "checkpoint": 1,
                },
                "Box by first wild shark": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "dk | fk | dt",
                },
                "After first wild shark": {
                    "id": 3,
                    "checkpoint": 1,
                    "fm_rules": "dk | fk",
                },
                "Pipe before jellyfish": {
                    "id": 4,
                    "checkpoint": 3,
                },
            },
            "Strawberry": {
                "Early box": {
                    "id": 1,
                    "checkpoint": 0,
                    "fm_rules": "dk | fk | dt",
                },
                "Circle room": {
                    "id": 2,
                    "checkpoint": 3,
                },
                "Box in circle room": {
                    "id": 3,
                    "checkpoint": 3,
                },
                "In jellyfish": {
                    "id": 4,
                    "checkpoint": 4,
                },
                "Dark shark room": {
                    "id": 5,
                    "checkpoint": 4,
                },
            },
            "Orange": {
                "Start": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Box by first wild shark": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "dk | fk | dt",
                },
                "Box by first ghosts": {
                    "id": 3,
                    "checkpoint": 2,
                },
                "Circle room": {
                    "id": 4,
                    "checkpoint": 3,
                },
                "Wild shark hallway": {
                    "id": 5,
                    "checkpoint": 3,
                },
            },
            "Apple": {
                "Start": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Box by first wild shark": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "dk | fk | dt",
                },
                "Pipe before jellyfish": {
                    "id": 3,
                    "checkpoint": 3,
                },
                "Final room": {
                    "id": 4,
                    "checkpoint": 6,
                },
            },
            "Melon": {
                "In jellyfish": {
                    "id": 1,
                    "checkpoint": 4,
                },
                "Box by jellyfish": {
                    "id": 2,
                    "checkpoint": 4,
                },
                "Small tunnel dark room": {
                    "id": 3,
                    "checkpoint": 4,
                },
                "Box left side final room": {
                    "id": 4,
                    "checkpoint": 6,
                },
                "Box behind stalagmites final room": {
                    "id": 5,
                    "checkpoint": 6,
                },
            },
            "Galaxian": {}
        },
        "Gashapons": {
            "Orange Chest": {
                "id": 48,
                "checkpoint": 3,
            },
            "Strawberry Chest": {
                "id": 49,
                "checkpoint": 4,
            },
            "Melon Chest": {
                "id": 50,
                "checkpoint": 6,
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 87,
                "checkpoint": 6,
            },
            "Score 24,000": {
                "id": 88,
                "checkpoint": 6,
                "fm_rules": "ms&as&os | ms&os&ss",
            },
            "Time Trial": {
                "id": 89,
                "checkpoint": 6,
            }
        }
    },
    "Pac-Marine Battle!": {
        "id": 34,
        "Checkpoints": {},
        "Clear": {},
        "Gold Medal": {},
        "Collectibles": {},
        "Gashapons": {},
        "Missions": {
            "Don't Die": {
                "id": 90,
            },
            "Time Trial": {
                "id": 91,
            }
        }
    },
    "Clumsy Bayou": {
        "id": 35,
        "Checkpoints": {
            1: {},
            2: {},
            3: {},
            4: {
                "fm_rules": "bb",
            },
            5: {},
            6: {},
            7: {},
            8: {},
            9: {},
            10: {
                "fm_rules": "rr | f",
                "am_rules": "fk | dt | sbb",
            },
            11: {},
            12: {},
            13: {
                "fm_rules": "rr",
                "am_rules": "dt",
            },
        },
        "Clear": {
            "checkpoint": 13,
        },
        "Gold Medal": {
            "checkpoint": 13,
        },
        "Collectibles": {
            "Cherry": {
                "Start slide": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Floating box rotating platforms after ghosts": {
                    "id": 2,
                    "checkpoint": 4,
                },
                "Split path button rotating platforms": {
                    "id": 3,
                    "checkpoint": 5,
                },
                "Floating box high seesaw": {
                    "id": 4,
                    "checkpoint": 6,
                    "fm_rules": "fk | dt",
                },
                "Button end rotating platforms": {
                    "id": 5,
                    "checkpoint": 10,
                },
            },
            "Strawberry": {
                "Start slide": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Floating box above log": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt",
                },
                "Side path button": {
                    "id": 3,
                    "checkpoint": 1,
                    "fm_rules": "bb",
                },
                "Split path seesaw": {
                    "id": 4,
                    "checkpoint": 5,
                },
                "Button end rotating platforms": {
                    "id": 5,
                    "checkpoint": 10,
                },
            },
            "Orange": {
                "Start slide": {
                    "id": 1,
                    "checkpoint": 0,
                },
                "Box side path": {
                    "id": 2,
                    "checkpoint": 1,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Box curved side path": {
                    "id": 3,
                    "checkpoint": 2,
                    "fm_rules": "bb | rr | fk | dt",
                },
                "Floating box before first ghosts": {
                    "id": 4,
                    "checkpoint": 2,
                    "fm_rules": "bb | fk | dt",
                },
                "Floating box split path above seesaws": {
                    "id": 5,
                    "checkpoint": 5,
                    "fm_rules": "fk | dt",
                    "am_rules": "sbb&f",
                    "ag_rules": "sbb",
                },
                "Split path button rotating platforms": {
                    "id": 6,
                    "checkpoint": 5,
                },
            },
            "Apple": {
                "Floating box side path": {
                    "id": 1,
                    "checkpoint": 1,
                    "fm_rules": "fk | dt",
                },
                "Floating box rotating platforms": {
                    "id": 2,
                    "checkpoint": 5,
                    "fm_rules": "sbb | fk | dt",
                    "am_rules": "rr",
                },
                "Split path seesaw": {
                    "id": 3,
                    "checkpoint": 5,
                },
                "Floating box before second ghosts": {
                    "id": 4,
                    "checkpoint": 7,
                },
                "Floating box after second ghosts": {
                    "id": 5,
                    "checkpoint": 8,
                },
                "Button end rotating platforms": {
                    "id": 6,
                    "checkpoint": 10,
                },
            },
            "Melon": {
                "Floating box above seesaw": {
                    "id": 1,
                    "checkpoint": 1,
                    "fm_rules": "fk | bb&dt",
                },
                "Box side path across seesaw": {
                    "id": 2,
                    "checkpoint": 4,
                    "fm_rules": "sbb",
                    "am_rules": "fk | dt | f",
                },
                "Floating box after log swings": {
                    "id": 3,
                    "checkpoint": 4,
                    "fm_rules": "rr | fk | dt",
                    "am_rules": "sbb&f",
                },
                "Floating box after ramp": {
                    "id": 4,
                    "checkpoint": 9,
                    "fm_rules": "rr&fk | rr&dt | fk&f | dt&f",
                    "am_rules": "fk | dt",
                },
            },
            "Galaxian": {}
        },
        "Gashapons": {
            "Orange Chest": {
                "id": 51,
                "checkpoint": 5,
                "fm_rules": "fk | dt",
                "am_rules": "sbb&f",
                "ag_rules": "sbb"
            },
            "Apple Chest": {
                "id": 52,
                "checkpoint": 12,
                "fm_rules": "fk | dt",
            },
            "Melon Chest": {
                "id": 53,
                "checkpoint": 13,
                "fm_rules": "sbb&fk | sbb&dt",
                "am_rules": "rr&fk | rr&dt&f",
                "ag_rules": "dt"
            }
        },
        "Missions": {
            "Collect All Fruits": {
                "id": 92,
                "checkpoint": 13,
                "fm_rules": "sbb&fk | sbb&dt",
                "am_rules": "rr&fk | rr&dt&f",
                "ag_rules": "dt"
            },
            "Defeat Enemies": {
                "id": 93,
                "checkpoint": 13,
                "fm_rules": "sbb&fk | sbb&dt",
                "am_rules": "rr&fk | rr&dt&f",
                "ag_rules": "dt"
            },
            "Time Trial": {
                "id": 94,
                "checkpoint": 13,
            }
        }
    },
    "Legendary Story": {
        "id": 36,
        "Checkpoints": {},
        "Clear": {
            "fm_rules": "sbb&fk&rr | sbb&dt&rr",
            "am_rules": "",
            "ag_rules": ""
        },
        "Gold Medal": {
            "fm_rules": "sbb&fk&rr | sbb&dt&rr",
            "am_rules": "",
            "ag_rules": ""
        },
        "Collectibles": {},
        "Gashapons": {},
        "Missions": {
            "Don't Die": {
                "id": 95,
                "fm_rules": "sbb&fk&rr | sbb&dt&rr",
                "am_rules": "",
                "ag_rules": ""
            },
            "Time Trial": {
                "id": 96,
                "fm_rules": "sbb&fk&rr | sbb&dt&rr",
                "am_rules": "",
                "ag_rules": ""
            }
        }
    },
    "Flying Dark Shadow": {
        "id": 37,
        "Checkpoints": {},
        "Clear": {
            "fm_rules": "sbb&rr&fk",
            "am_rules": "",
            "ag_rules": ""
        },
        "Gold Medal": {
            "fm_rules": "sbb&rr&fk",
            "am_rules": "",
            "ag_rules": ""
        },
        "Collectibles": {},
        "Gashapons": {},
        "Missions": {
            "Don't Die": {
                "id": 97,
                "fm_rules": "sbb&rr&fk",
                "am_rules": "",
                "ag_rules": ""
            },
            "Time Trial": {
                "id": 98,
                "fm_rules": "sbb&rr&fk",
                "am_rules": "",
                "ag_rules": ""
            }
        }
    }
}

golden_fruit_data = {
    "Golden Cherry": 0,
    "Golden Strawberry": 1,
    "Golden Apple": 2,
    "Golden Orange": 3,
    "Golden Melon": 4
}

key_data = {
    "Windy Woods Key": 0,
    "Thunder Snow Mountain Key": 1,
    "Fiery Caverns Key": 2,
    "Dim Underwaters Key": 3,
    "Ghost Island Key": 4
}

costume_data = {
    "Hunter (Green)": 1,
    "Hunter (Brown)": 2,
    "Hunter (Blue)": 3,
    # "Street (Blue)": 4,
    # "Street (Red)": 5,
    # "Street (Pink)": 6,
    "Cowboy (Brown)": 7,
    "Cowboy (Red)": 8,
    "Cowboy (Pink)": 9,
    "Ushanka (Brown)": 10,
    "Ushanka (Red)": 11,
    "Ushanka (Blue)": 12,
    "Explorer (White)": 13,
    "Explorer (Green)": 14,
    "Explorer (Pink)": 15,
    "Diver (Blue)": 16,
    "Diver (Green)": 17,
    "Diver (Pink)": 18,
    "Blinky": 19,
    "Inky": 20,
    "Clyde": 21,
    "Pinky": 22,
    "Magician (Black)": 23,
    "Magician (Purple)": 24,
    "Magician (Green)": 25,
    "Pac-Knight": 26,
    #"Toc-Man": 27,
    "Pac-Wizard": 28,
    "Orson": 29,
    #"Pac-Land": 30,
    "Spooky": 31,
    #No sonic dlc for you
    # "Holiday (Red)": 33,
    # "Holiday (Green)": 34,
    # "Holiday (Blue)": 35,
    # "Birthday Hat": 36
}

exc_costumes = {
    "excluded_costumes": [4, 5, 6, 27, 30, 32, 33, 34, 35, 36],
}

fruit_switch_data = {
    "Cherry Switch": 0,
    "Strawberry Switch": 1,
    "Orange Switch": 2,
    "Apple Switch": 3,
    "Melon Switch": 4
}

movement_data = {
    "Progressive Butt Bounce": 0,
    "Flip Kick": 1,
    "Rev Roll": 2,
    "Pac-Dot Attack": 3,
    "Flutter": 4,
    "Progressive Dolphin Kick": 5
}

filler_data = {
    "1 Pac-Dot": 0,
    "5 Pac-Dots": 1,
    "10 Pac-Dots": 2,
    "100 Points": 3,
    "200 Points": 4,
    "500 Points": 5,
    "1000 Points": 6,
    "Extra Life": 7,
}

trap_data = {
    "Voice line Trap": 0
}
