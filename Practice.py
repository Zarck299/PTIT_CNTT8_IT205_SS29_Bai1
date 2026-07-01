from abc import ABC, abstractmethod
class BaseVehicle(ABC):
    def __init__(self, plate):
        self.plate = plate
        self.__odometer = 0
    @property
    def odometer(self):
        return self.__odometer
    @abstractmethod
    def calculate_efficiency(self):
        pass
    def drive(self, distance):
        if distance <= 0:
            raise ValueError("Quãng đường phải lớn hơn 0!")
        self.__odometer += distance
    def __lt__(self, other):
        return self.__odometer < other.__odometer
    @staticmethod
    def validate_license_plate(plate):
        return len(plate) == 9 and plate.startswith("29")
class AutonomousFeature:
    def calculate_efficiency(self):
        return 95.0
class ElectricBus(BaseVehicle):
    def calculate_efficiency(self):
        result = 100 - (self.odometer * 0.005)
        if result < 50:
            return 50.0
        return result
class RoboBus(ElectricBus, AutonomousFeature):
    def calculate_efficiency(self):
        electric = ElectricBus.calculate_efficiency(self)
        auto = AutonomousFeature.calculate_efficiency(self)
        return (electric + auto)/2
def print_menu():
    current_vehicle = None
    while True:
        print("\n════ SMART TRANSIT MENU ════")
        print("1. Khởi tạo & Đăng ký xe lai RoboBus mới")
        print("2. Giả lập vận hành & Kiểm tra hiệu suất")
        choice = int(input("Chọn chức năng(1-2): "))
        if choice == 1:
            print("Khởi tạo biển số xe mới: ")
            while True:
                plate = input("Nhập biển số xe mới: ")
                if BaseVehicle.validate_license_plate(plate):
                    current_vehicle = RoboBus(plate)
                    print("\n[Thành công]: Khởi tạo phương tiện RoboBus thành công!")
                    print("\n[MRO Architecture]: ", end="")
                    for cls in RoboBus.__mro__:
                        print(cls.__name__, end=" -> ")
                    print()
                    break
                else:
                    print("Biển số không hợp lệ. Vui lòng nhập lại!")
        elif choice == 2:
            if current_vehicle is None:
                print("Bạn chưa khởi tạo xe")
                continue
            try:
                distance = float(input("Nhập quãng đường đã đi: "))
                current_vehicle.drive(distance)
                print("\n[Thành công]: Cập nhật lộ trình xe chạy thành công.")
                print(f"Tổng quãng đường tích lũy (Odometer): {current_vehicle.odometer:.1f} km")
                print(
                    f"Hiệu suất tiêu thụ năng lượng tích hợp: "
                    f"{current_vehicle.calculate_efficiency():.1f}%"
                )
            except ValueError:
                print("Lỗi! Chỉ được nhập số dương.")
        else:
            print("Lựa chọn không hợp lệ!")
if __name__ == "__main__":
    print_menu()