from operator import itemgetter

from tabulate import tabulate

def get_status(hp):
    if hp <= 0:
        return "Đã gục ngã"
    if hp < 50:
        return "Nguy hiểm"
    if hp < 100:
        return "Ổn định"
    return "Sung sức"

def display_players(records):
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return
    table = []
    for player in records:
        table.append(
            [
                player["player_id"],
                player["name"],
                player["hp"],
                player["mana"],
                player["gold"],
                player["level"],
                get_status(player["hp"])
            ]
        )
    print("\n--- DANH SÁCH NGƯỜI CHƠI ---")
    print(tabulate(table, headers=["Mã", "Tên", "HP", "Mana", "Gold", "Level", "Trạng thái"], tablefmt="grid"))

def show_leaderboard(records):
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return
    ranking = sorted(records, key=lambda p: (p["level"], p["gold"], p["hp"]), reverse=True)
    table = []
    for rank, player in enumerate(ranking, start = 1):
        table.append(
            [
                rank,
                player["name"],
                player["level"],
                player["gold"],
                player["hp"]
            ]
        )
    print("\n--- BẢNG XẾP HẠNG NGƯỜI CHƠI ---")
    print(tabulate(table, headers=["Hạng", "Tên", "Level", "Gold", "HP"], tablefmt="grid"))