import utils

def tie_breaker() -> int:
    flag = True
    while flag:
        flag = False
        p1 = utils.roll_two_d6()
        p2 = utils.roll_two_d6()
        result_1 = p1[0] + p1[1]
        result_2 = p2[0] + p2[1]
        if result_1 > result_2:
            return 1
        elif result_1 < result_2:
            return 2
        else:
            flag = True

def turn_decision(player_current, player_opponent) -> str | tuple[int, int] | None:
    print(player_current["name"] + "'s turn")
    print("your score : " + str(player_current["score"]) + " | your opponent's score : " + str(player_opponent["score"]))
    decision = input("choose to roll the dice or to pass : ")
    while decision != "r" and decision != "p":
        decision = input("Incorrect input, please try again\nchoose to roll the dice or to pass :")
    if decision == "r":
        return utils.roll_two_d6()
    else:
        return None

def creat_player(name):
    score = 0
    dic = {"name":name, "score":score}
    return dic