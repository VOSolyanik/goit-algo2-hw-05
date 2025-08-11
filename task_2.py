
import random
import re
import time
from hyperloglog import HyperLogLog
from ipaddress import IPv4Address
from typing import List

def load_log_file(file_path: str) -> List[str]:
    ip_pattern = re.compile(r'\b\d{1,3}(\.\d{1,3}){3}\b')
    ip_addresses = []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            for line in file:
                match = ip_pattern.search(line)
                if match:
                    ip_addresses.append(match.group())
    except FileNotFoundError:
        print(f"Файл {file_path} не знайдено. Перевірте шлях до файлу.")
    except UnicodeDecodeError:
        print(f"Помилка кодування. Спробуйте змінити кодування файлу.")

    return ip_addresses

def generate_ips(count: int):
    """Generate a list of IPv4 addresses (not necessarily unique)."""
    return [str(IPv4Address(random.randint(0, (1 << 32) - 1))) for _ in range(count)]


def exact_count(ip_addresses: List[str]) -> int:
    return len(set(ip_addresses))

def approximate_count(ip_addresses: List[str]) -> int:
    hll = HyperLogLog(0.01)
    for ip in ip_addresses:
        hll.add(ip)
    return len(hll)

def main() -> None:
    file_path = "lms-stage-access.log"
    
    print("Завантаження даних")
    ip_addresses = load_log_file(file_path)

    if not ip_addresses:
        print("Не знайдено жодної IP-адреси.")
        return
    
    print(f"Завантажено {len(ip_addresses)} IP-адрес")

    # ip_addresses = generate_ips(1000000)  # Генерація 1,000,000 IP-адрес для тестування

    # Точний підрахунок
    start_time = time.time()
    exact_result = exact_count(ip_addresses)
    exact_time = time.time() - start_time

    # Наближений підрахунок
    start_time = time.time()
    approximate_result = approximate_count(ip_addresses)
    approximate_time = time.time() - start_time

    print("\nРезультати порівняння:")
    print(f"{'':<25}{'Точний підрахунок':<20}{'HyperLogLog':<20}")
    print(f"{'Унікальні елементи':<25}{exact_result:<20}{approximate_result:<20}")
    print(f"{'Час виконання (сек.)':<25}{exact_time:<20.6f}{approximate_time:<20.6f}")

if __name__ == "__main__":
    main()