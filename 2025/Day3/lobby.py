class BatteryBank:
    def __init__(self, batteries: str):
        self.batteries: list[int] = [int(battery) for battery in batteries]

    def maximum_voltage(self) -> int:
        first_battery = max(self.batteries[:-1])
        second_battery = max(self.batteries[self.batteries.index(first_battery) + 1 :])
        return int(str(first_battery) + str(second_battery))

    def advanced_maximum_voltage(self) -> int:
        current_battery_array = self.batteries.copy()
        used_batteries = []
        for i in range(11, 0, -1):
            best_battery = max(current_battery_array[:-i])
            used_batteries.append(best_battery)
            current_battery_array = current_battery_array[
                current_battery_array.index(best_battery) + 1 :
            ]
        used_batteries.append(max(current_battery_array))
        final_voltage = ""
        for int_voltage in used_batteries:
            final_voltage += str(int_voltage)
        return int(final_voltage)


def load_batteries_from_file(file_path: str) -> list[BatteryBank]:
    battery_banks: list[BatteryBank] = []
    with open(file_path, "r") as file:
        for line in file:
            battery_banks.append(BatteryBank(line.strip()))
    return battery_banks


# correct part 1
# correct part 2

if __name__ == "__main__":
    banks = load_batteries_from_file("input.txt")
    max_voltage = 0
    for bank in banks:
        max_voltage += bank.advanced_maximum_voltage()
    print(f"Total maximum advanced voltage: {max_voltage}")
