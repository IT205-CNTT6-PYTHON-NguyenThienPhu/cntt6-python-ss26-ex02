# (1) PHÂN TÍCH LỖI - CODE REVIEW
# -------------------------------------------------
# Vòng lặp for hero in team_heroes: hero.use_ultimate() thể hiện tính chất Đa hình (Polymorphism).
# Nghĩa là cùng một lời gọi hàm use_ultimate(), nhưng mỗi đối tượng sẽ thực thi theo cách riêng
# (Mage tung chiêu Mưa Sao Băng, Assassin tung chiêu Ám Sát).
#
# Với code cũ (không dùng abc), đối tượng Assassin vẫn được tạo ra thành công.
# Game chỉ văng lỗi NotImplementedError đúng lúc giao tranh, khi hệ thống gọi hero.use_ultimate().
# Việc báo lỗi muộn như vậy là thảm họa vì người chơi đã vào trận, đang chơi thì game mới crash.
#
# Nếu dùng abc và @abstractmethod, khi lớp Assassin không ghi đè use_ultimate(),
# lỗi sẽ văng ra ngay lúc khởi tạo đối tượng (tức là lúc loading ván đấu).
# Đây chính là nguyên lý Fail Fast: phát hiện lỗi càng sớm càng tốt, tránh để lỗi xảy ra trong runtime.
#
# Fail Fast giúp hệ thống báo lỗi ngay khi load trận, người lập trình sẽ biết ngay lớp con chưa hoàn chỉnh,
# thay vì để người chơi trải nghiệm dở dang rồi mới crash.

# (2) SỬA LỖI - REFACTORING
# -------------------------------------------------
from abc import ABC, abstractmethod

# Lớp cha: Khuôn mẫu Tướng
class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        pass

# Lớp con 1: Pháp Sư
class Mage(Hero):
    def use_ultimate(self):
        print("Pháp Sư tung chiêu: MƯA SAO BĂNG!")

# Lớp con 2: Sát Thủ
class Assassin(Hero):
    def use_ultimate(self):
        print("Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

# --- KỊCH BẢN SAU KHI SỬA ---
print("--- LOADING TRẬN ĐẤU ---")
team_heroes = [Mage(), Assassin()]
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
for hero in team_heroes:
    hero.use_ultimate()
