'''
Sơ đồ cấu trúc: * Champion (Abstract Base Class - ABC) đóng vai trò là "giao kèo" (contract), định nghĩa các thuộc tính và phương thức bắt buộc.

Warrior và Mage kế thừa Champion. Các lớp này cụ thể hóa logic chiến đấu mà không làm ảnh hưởng đến cấu trúc tổng thể của hệ thống.

Phân tích Đa hình (Polymorphism):

Hàm calculate_skill_damage() được định nghĩa là @abstractmethod trong lớp cha. Mỗi lớp con thực thi (implement) logic riêng dựa trên đặc tính hệ tộc.

Lợi ích: Khi Studio muốn thêm hệ mới (như Assassin), bạn chỉ cần tạo class mới kế thừa Champion và định nghĩa lại hàm này. Hệ thống quản lý chính không cần thay đổi bất kỳ dòng code nào (tuân thủ Open/Closed Principle).

Phân tích Nạp chồng toán tử:

__add__: Cho phép linh hoạt cộng dồn giữa Champion với Champion hoặc với int/float. Khi cộng với int/float, chúng ta kiểm tra kiểu dữ liệu của other để xử lý việc khởi tạo tổng từ 0.

__gt__: Giúp mã nguồn so sánh trực quan if c1 > c2, làm code trở nên tường minh và dễ đọc hơn thay vì gọi getter lồng nhau.

'''

from abc import ABC, abstractmethod

class Champion(ABC):
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        pass

    def get_combat_power(self):
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        val = other.get_combat_power() if isinstance(other, Champion) else other
        return self.get_combat_power() + val

    def __radd__(self, other): # Hỗ trợ cộng khi số đứng trước: 0 + champion
        return self.__add__(other)

    def __gt__(self, other):
        return self.get_combat_power() > other.get_combat_power()

class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus if shield_bonus > 0 else 100

    def calculate_skill_damage(self):
        return (self.base_atk * 2) + self.shield_bonus

class Mage(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power if ability_power > 0 else 1.0

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power

# --- QUẢN LÝ HỆ THỐNG ---
class AutoBattlerManager:
    def __init__(self):
        self.pool = {
            "WAR01": Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
            "WAR02": Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
            "MAG01": Mage("MAG01", "Rikkei Wizard", 800, 500, 1.5)
        }

    def display_pool(self):
        print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
        print(f"{'Mã':<7} | {'Tên tướng':<18} | {'Hệ':<8} | {'HP':<5} | {'ATK':<5} | {'Chỉ số riêng':<15} | {'Chiến lực'}")
        print("-" * 100)
        for c in self.pool.values():
            stat = f"Armor: {c.shield_bonus}" if isinstance(c, Warrior) else f"Mana/AP: {c.ability_power}"
            print(f"{c.champion_id:<7} | {c.name:<18} | {type(c).__name__:<8} | {c.base_hp:<5} | {c.base_atk:<5} | {stat:<15} | {c.get_combat_power():.0f}")

    def add_champion(self):
        choice = input("Chọn hệ (1 - Warrior, 2 - Mage): ")
        cid = input("Nhập mã tướng: ")
        if cid in self.pool:
            print("Lỗi: Mã tướng đã tồn tại!")
            return
        name = input("Nhập tên: ")
        hp = int(input("Nhập HP: "))
        atk = int(input("Nhập ATK: "))
        if choice == '1':
            armor = int(input("Nhập Armor: "))
            self.pool[cid] = Warrior(cid, name, hp, atk, armor)
        else:
            ap = float(input("Nhập Ability Power: "))
            self.pool[cid] = Mage(cid, name, hp, atk, ap)
        print(f"Thêm thành công! Mã: {cid} | Chiến lực: {self.pool[cid].get_combat_power():.0f}")

    def compare_champions(self):
        id1 = input("Nhập mã tướng 1: ")
        id2 = input("Nhập mã tướng 2: ")
        if id1 not in self.pool or id2 not in self.pool:
            print("Mã không hợp lệ!")
            return
        c1, c2 = self.pool[id1], self.pool[id2]
        print(f"Kết quả: {id1} {'mạnh hơn' if c1 > c2 else 'yếu hơn hoặc bằng'} {id2}")

    def calculate_squad_power(self):
        ids = input("Nhập danh sách mã tướng (phân tách bằng dấu phẩy): ").replace(" ", "").split(",")
        total = 0.0
        for cid in ids:
            if cid in self.pool:
                total += self.pool[cid]
            else:
                print(f"Mã tướng {cid} không hợp lệ, bỏ qua!")
        print(f"Tổng chiến lực đội hình: {total:.0f}")

# Main loop điều khiển
manager = AutoBattlerManager()
while True:
    print("\n1. Hiển thị bể tướng | 2. Thêm tướng | 3. So sánh | 4. Tổng chiến lực | 5. Thoát")
    cmd = input("Chọn chức năng: ")
    if cmd == '1': manager.display_pool()
    elif cmd == '2': manager.add_champion()
    elif cmd == '3': manager.compare_champions()
    elif cmd == '4': manager.calculate_squad_power()
    elif cmd == '5': break