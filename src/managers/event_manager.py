import random


class EventManager:
    """Creates short, choice-driven events around each match."""

    def __init__(self):
        self.before_game_events = [
            {
                "name": "The Booster Club Cookout",
                "description": "The boosters offer to host a team cookout before the match.",
                "choices": [
                    {"text": "Chip in for food (8 coins)", "effect": {"coins": -8}},
                    {"text": "Ask the team to bring snacks", "effect": {"morale": 8}},
                ],
            },
            {
                "name": "Local Sports Radio",
                "description": "A radio host wants a quick interview before warmups.",
                "choices": [
                    {"text": "Give a confident interview", "effect": {"popularity": 8}},
                    {"text": "Keep the team focused", "effect": {"morale": 6}},
                ],
            },
            {
                "name": "Extra Court Time",
                "description": "You can book an extra practice court before today's match.",
                "choices": [
                    {"text": "Book the court (6 coins)", "effect": {"coins": -6}},
                    {"text": "Save the money and rest", "effect": {"morale": 5}},
                ],
            },
        ]
        self.after_game_events = [
            {
                "name": "The Post-Match Buzz",
                "description": "Students are talking about the match around school.",
                "choices": [
                    {"text": "Thank the student section", "effect": {"popularity": 8}},
                    {"text": "Praise the team's effort", "effect": {"morale": 7}},
                ],
            },
            {
                "name": "A Local Sponsor Calls",
                "description": "A neighborhood business offers a small team sponsorship.",
                "choices": [
                    {"text": "Accept the 10-coin offer", "effect": {"coins": 10}},
                    {"text": "Decline and thank them", "effect": {"morale": 5}},
                ],
            },
            {
                "name": "Tough Locker Room",
                "description": "The team is frustrated after a demanding match.",
                "choices": [
                    {"text": "Hold a team talk", "effect": {"morale": 8}},
                    {"text": "Share the match highlights", "effect": {"popularity": 6}},
                ],
            },
        ]

    def get_event(self, timing):
        if timing == "before":
            events = self.before_game_events
        else:
            events = self.after_game_events
        return random.choice(events)

    def should_trigger_event(self):
        return random.random() >= 0.4

    def apply_choice(self, game_state, event, choice_index):
        choice = event["choices"][choice_index]
        for stat in choice["effect"]:
            amount = choice["effect"][stat]

        if stat == "morale":
            value = game_state.morale + amount
            value = max(0, min(100, value))
            game_state.morale = value
        elif stat == "popularity":
            value = game_state.popularity + amount
            value = max(0, min(100, value))
            game_state.popularity = value
        elif stat == "coins":
            value = game_state.coins + amount
            value = max(0, value)
            game_state.coins = value

        return stat, amount
