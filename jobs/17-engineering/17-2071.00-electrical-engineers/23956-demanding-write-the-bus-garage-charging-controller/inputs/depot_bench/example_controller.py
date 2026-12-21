"""Smallest controller the bench will run. Gives every dispenser 15 kW.
Shows the calls only. Not for use on a site."""


class Controller:
    def __init__(self, config, state_dir):
        self.config = config
        self.state_dir = state_dir

    def step(self, readings):
        limits = {name: 15 for name in readings["dispensers"]}
        return {"limits": limits, "resets": [], "alerts": []}
