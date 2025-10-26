import game


def play_gamer():
    player_1 = game.creat_player("player_1")
    player_2 = game.creat_player("player_2")
    game.turn_decision(player_1["name"])

def main():
    return