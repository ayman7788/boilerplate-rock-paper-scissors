from collections import Counter


def beats(move):
    return {"R": "P", "P": "S", "S": "R"}[move]


def player(
    prev_play,
    opponent_history=[],
    my_history=[],
    play_order={},
):
    if prev_play == "":
        opponent_history.clear()
        my_history.clear()
        play_order.clear()
        guess = "P"
        my_history.append(guess)
        return guess

    opponent_history.append(prev_play)
    opp = opponent_history
    me = my_history

    # 1. Fixed cycle bot (R, R, P, P, S) starting at any offset
    cycle = ["R", "R", "P", "P", "S"]
    if len(opp) >= 6:
        for shift in range(5):
            matches = sum(
                1 for i in range(len(opp)) if opp[i] == cycle[(i + shift) % 5]
            )
            if matches / len(opp) >= 0.85:
                next_opp = cycle[(len(opp) + shift) % 5]
                guess = beats(next_opp)
                me.append(guess)
                return guess

    # 2. Reactive bot that counters our last move
    if len(me) >= 3:
        kris_matches = sum(1 for i in range(1, len(opp)) if opp[i] == beats(me[i - 1]))
        if kris_matches / (len(opp) - 1) > 0.65:
            guess = beats(beats(me[-1]))
            me.append(guess)
            return guess

    # 3. Pattern / frequency bots based on our recent moves
    if len(me) >= 3:
        seq = "".join(me[-3:])
        play_order[seq] = play_order.get(seq, 0) + 1

    guess = "P"
    if len(me) >= 2:
        last_two = "".join(me[-2:])
        candidates = [last_two + m for m in ["R", "P", "S"]]
        best_seq = max(candidates, key=lambda k: play_order.get(k, 0))
        if play_order.get(best_seq, 0) > 0:
            pred_my_next = best_seq[-1]
            guess = beats(beats(pred_my_next))
        else:
            guess = beats(beats(Counter(me).most_common(1)[0][0]))

    me.append(guess)
    return guess