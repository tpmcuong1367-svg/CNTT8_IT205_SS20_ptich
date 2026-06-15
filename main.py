import logging

logging.basicConfig(
    filename='roster_app.log',
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

roster = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"}
]

def calculate_actual_pay(player):
    """Tính lương thực nhận dựa trên status."""
    salary = player.get("salary", 0)
    return salary if player.get("status") == "Active" else salary * 0.5

def display_roster(roster_list):
    if not roster_list:
        print("Đội hình hiện đang trống.")
        return
    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | {'Trạng thái'}")
    print("-" * 80)
    for p in roster_list:
        name_display = f"{p.get('name', 'Unknown')} [DỰ BỊ]" if p.get('status') == "Benched" else p.get('name', 'Unknown')
        print(f"{p.get('player_id'):<8} | {name_display:<20} | {p.get('role'):<15} | {p.get('salary', 0):<12,.1f} | {p.get('status', 'Unknown')}")
    logging.info("Coach viewed the team roster.")

def sign_player(roster_list):
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    p_id = input("Nhập mã tuyển thủ: ").strip().upper()
    if any(p["player_id"] == p_id for p in roster_list):
        print(f"Lỗi: Mã tuyển thủ {p_id} đã tồn tại.")
        logging.warning(f"Failed to sign player - Duplicate player ID {p_id}")
        return
    name = input("Nhập tên tuyển thủ: ")
    role = input("Nhập vị trí thi đấu: ")
    try:
        salary = float(input("Nhập mức lương hàng tháng: "))
        if salary <= 0: raise ValueError
        roster_list.append({"player_id": p_id, "name": name, "role": role, "salary": salary, "status": "Active"})
        print(f"Thành công: Đã chiêu mộ {name}.")
        logging.info(f"Signed new player {name} with salary {salary}")
    except ValueError:
        print("Lương phải là số dương.")
        logging.warning("Failed to sign player - Invalid salary input")

def update_player_status(roster_list):
    p_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    player = next((p for p in roster_list if p["player_id"] == p_id), None)
    if not player:
        print(f"Không tìm thấy tuyển thủ mang mã {p_id}.")
        logging.warning(f"Failed to update player - Player ID {p_id} not found")
        return
    print(f"\nTuyển thủ: {player['name']}\nLương: {player['salary']}\nTrạng thái: {player['status']}")
    choice = input("1. Cập nhật lương\n2. Cập nhật trạng thái\nChọn (1-2): ")
    try:
        if choice == '1':
            old_s = player['salary']
            player['salary'] = float(input("Nhập lương mới: "))
            logging.info(f"Updated player {p_id} salary from {old_s} to {player['salary']}")
        elif choice == '2':
            player['status'] = "Benched" if player['status'] == "Active" else "Active"
            logging.info(f"Updated player {p_id} status to {player['status']}")
    except ValueError: print("Lỗi nhập liệu.")

def generate_payroll_report(roster_list):
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return
    total = 0
    try:
        for p in roster_list:
            pay = calculate_actual_pay(p)
            print(f"{p['player_id']}: {p['name']} | {p['status']} | {p['salary']} | {pay}")
            total += pay
        print(f"Tổng quỹ lương: {total}")
        logging.info(f"Generated monthly payroll report. Total: {total}")
    except KeyError as e:
        print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
        logging.error(f"Missing key while generating payroll report: {e}")

def main():
    while True:
        print("\n1. Xem đội hình | 2. Chiêu mộ | 3. Cập nhật | 4. Báo cáo | 5. Thoát")
        c = input("Chọn: ")
        if c == '1': display_roster(roster)
        elif c == '2': sign_player(roster)
        elif c == '3': update_player_status(roster)
        elif c == '4': generate_payroll_report(roster)
        elif c == '5': break

main()