from abc import ABC, abstractmethod


class Champion(ABC):
    """
    Lớp trừu tượng Champion
    """

    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        """
        Tính sát thương kỹ năng
        """
        pass

    def get_combat_power(self):
        """
        Tính chiến lực
        """
        return self.base_hp + self.calculate_skill_damage() * 1.5

    def __add__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()

        if isinstance(other, (int, float)):
            return self.get_combat_power() + other

        return NotImplemented

    def __radd__(self, other):
        return self.__add__(other)

    def __gt__(self, other):
        return self.get_combat_power() > other.get_combat_power()


class Warrior(Champion):
    """
    Tướng Warrior
    """

    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):
    """
    Tướng Mage
    """

    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power


def find_champion(champion_pool, champion_id):
    for champion in champion_pool:
        if champion.champion_id == champion_id:
            return champion
    return None


def display_champions(champion_pool):
    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")

    for champion in champion_pool:

        if isinstance(champion, Warrior):
            role = "Warrior"
            special = f"Armor: {champion.shield_bonus}"

        else:
            role = "Mage"
            special = f"Mana: {champion.ability_power}"

        print(
            f"{champion.champion_id} | "
            f"{champion.name} | "
            f"{role} | "
            f"HP: {champion.base_hp} | "
            f"ATK: {champion.base_atk} | "
            f"{special} | "
            f"Chiến lực: {champion.get_combat_power():.0f}"
        )


champion_pool = [
    Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
    Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
    Mage("MAG01", "Rikkei Wizard", 800, 500, 2.0)
]

while True:
    print("\n===== RIKKEI RPG AUTO BATTLER =====")
    print("1. Hiển thị bể tướng")
    print("2. Thêm quân cờ mới")
    print("3. So sánh 2 quân cờ")
    print("4. Tính tổng chiến lực đội hình")
    print("5. Thoát")

    choice = input("Chọn chức năng (1-5): ")

    if choice == "1":
        display_champions(champion_pool)

    elif choice == "2":

        role = input("Chọn hệ (1-Warrior, 2-Mage): ")

        champion_id = input("Nhập mã tướng: ")

        if find_champion(champion_pool, champion_id):
            print("Mã tướng đã tồn tại!")
            continue

        name = input("Nhập tên tướng: ")

        try:
            hp = int(input("Nhập HP: "))
            atk = int(input("Nhập ATK: "))
        except ValueError:
            print("Dữ liệu không hợp lệ")
            continue

        if role == "1":

            armor = int(input("Nhập Armor: "))

            champion = Warrior(
                champion_id,
                name,
                hp,
                atk,
                armor
            )

        elif role == "2":

            ap = float(input("Nhập Ability Power: "))

            champion = Mage(
                champion_id,
                name,
                hp,
                atk,
                ap
            )

        else:
            print("Hệ không hợp lệ")
            continue

        champion_pool.append(champion)

        print("Thêm tướng thành công!")
        print(
            f"Mã: {champion.champion_id} | "
            f"Tên: {champion.name} | "
            f"Chiến lực: {champion.get_combat_power():.0f}"
        )

    elif choice == "3":

        id1 = input("Nhập mã tướng thứ nhất: ")
        id2 = input("Nhập mã tướng thứ hai: ")

        champion1 = find_champion(champion_pool, id1)
        champion2 = find_champion(champion_pool, id2)

        if champion1 is None:
            print(f"Mã tướng {id1} không hợp lệ, bỏ qua!")
            continue

        if champion2 is None:
            print(f"Mã tướng {id2} không hợp lệ, bỏ qua!")
            continue

        if champion1 > champion2:
            print(
                f"{champion1.champion_id} - "
                f"{champion1.name} mạnh hơn "
                f"{champion2.champion_id} - "
                f"{champion2.name}"
            )
        else:
            print(
                f"{champion2.champion_id} - "
                f"{champion2.name} mạnh hơn "
                f"{champion1.champion_id} - "
                f"{champion1.name}"
            )

    elif choice == "4":

        ids = input(
            "Nhập danh sách mã tướng: "
        ).split(",")

        total_power = 0

        for champion_id in ids:

            champion_id = champion_id.strip()

            champion = find_champion(
                champion_pool,
                champion_id
            )

            if champion is None:
                print(
                    f"Mã tướng {champion_id} "
                    f"không hợp lệ, bỏ qua!"
                )
                continue

            total_power += champion

        print(
            f"Tổng chiến lực đội hình: "
            f"{total_power:.0f}"
        )

    elif choice == "5":
        print(
            "Cảm ơn bạn đã sử dụng "
            "Rikkei RPG - Auto-Battler Manager!"
        )
        break

    else:
        print("Lựa chọn không hợp lệ")