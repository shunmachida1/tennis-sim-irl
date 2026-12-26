
class GameState:
    def __init__(self):
        self.reset()

    def reset(self):
        self.popularity = 70
        self.morale = 100
        self.wins = 0
        self.losses = 0
        self.coins = 20
        self.roster = None

        
