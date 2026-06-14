def standard_player_id(player_id):
    return player_id.strip().upper()

def find_player(list, player_id):
    player_id = standard_player_id(player_id)
    for index, player in enumerate(list):
        if player["player_id"] == player_id:
            return index
    return -1