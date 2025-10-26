import game
import utils

def decision_and_verification(turn_pass, player_1, player_2):
    decision = game.turn_decision(player_1, player_2)
    if decision:
        turn_pass[0] = 0
        player_1["score"] += decision[0] + decision[1]
    else:
        turn_pass[0] += 1
    if turn_pass[0] == 2:
        result = utils.closer_to_target(player_1["score"], player_2["score"])
        if result == 1:
            print(player_1["name"] + "wins!")
            return False
        elif result == 2:
            print(player_2["name"] + "wins!")
            return False
        else:
            game.tie_breaker()
    if utils.is_bust(player_1["score"]):
        print(player_2["name"] + " wins!")
        return False
    if utils.is_exact_100(player_1["score"]):
        print(player_2["name"] + " wins!")
        return False
    return True

def play_gamer():
    player_1 = game.creat_player("player_1")
    player_2 = game.creat_player("player_2")
    turn_pass = [0]
    turn = 0
    flag = True
    while flag:
        if turn % 2 == 0:
            flag = decision_and_verification(turn_pass, player_1, player_2)
        if turn % 2 == 1:
            flag = decision_and_verification(turn_pass, player_2, player_1)
        turn += 1
        print(turn_pass)


def main():
    play_gamer()
    return

if __name__ == "__main__":
    main()