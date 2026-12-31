import csv
import random


def _make_player(person, role, marker):
    attributes = {
        "power": random.randint(50, 99),
        "accuracy": random.randint(50, 99),
        "agility": random.randint(50, 99),
        "spin": random.randint(50, 99),
    }
    return {
        **person,
        "image": "assets/images/empty_picture.png",
        "role": role,
        "marker": marker,
        "grade": random.randint(9, 12),
        "record": {"wins": 0, "losses": 0},
        "attributes": attributes,
        "overall": sum(attributes.values()) // len(attributes),
    }


def _apply_star_player_mechanic(players):
    """Give one generated player an overall in the 90s."""
    star = random.choice(players)
    star["attributes"] = {
        attribute: random.randint(90, 99)
        for attribute in star["attributes"]
    }
    star["overall"] = sum(star["attributes"].values()) // len(star["attributes"])
    star["star_player"] = True


def assign_player_roles(roster):
    """Assign each squad's roles from current overall rankings."""
    for squad in ("varsity", "junior varsity"):
        players = roster.get(squad, [])
        players.sort(key=lambda player: player.get("overall", 0), reverse=True)
        # Keep two ranked singles, plus a third singles slot when an odd
        # roster would otherwise leave one doubles player without a partner.
        singles_count = min(2, len(players))
        if (len(players) - singles_count) % 2:
            singles_count += 1
        for index, player in enumerate(players):
            if index < singles_count:
                player["role"] = f"#{index + 1} Singles"
                player["marker"] = "S"
            else:
                pair_index = (index - singles_count) // 2 + 1
                player["role"] = f"#{pair_index} Doubles Pair"
                player["marker"] = "D"
    return roster


def generate_roster():
    with open("assets/datasets/male_names_split.csv", newline="", encoding="utf-8") as names_file:
        names = list(csv.DictReader(names_file))

    selected = random.sample(names, 18)
    roster = {"varsity": [], "junior varsity": [], "coaches": []}
    players = [_make_player(person, "", "") for person in selected[:16]]
    _apply_star_player_mechanic(players)
    players.sort(key=lambda player: player["overall"], reverse=True)
    roster["varsity"] = players[:8]
    roster["junior varsity"] = players[8:]
    assign_player_roles(roster)
    for person in selected[16:18]:
        roster["coaches"].append({
            **person,
            "image": "assets/images/empty_picture.png",
            "role": "Coach",
            "marker": None,
        })
    return roster


def fill_missing_player_details(roster):
    """Add player stats to saves created before the stats fields existed."""
    for squad in ("varsity", "junior varsity"):
        for player in roster.get(squad, []):
            if "attributes" not in player:
                attributes = {
                    "power": random.randint(50, 99),
                    "accuracy": random.randint(50, 99),
                    "agility": random.randint(50, 99),
                    "spin": random.randint(50, 99),
                }
                player["attributes"] = attributes
                player["overall"] = sum(attributes.values()) // len(attributes)
            elif "overall" not in player:
                values = player["attributes"].values()
                player["overall"] = sum(values) // len(player["attributes"])
            player.setdefault("grade", random.randint(9, 12))
            player.setdefault("record", {"wins": 0, "losses": 0})
    return assign_player_roles(roster)
