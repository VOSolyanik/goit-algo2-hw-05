import mmh3

class BloomFilter:
    def __init__(self, size, num_hashes):
        self.size = size
        self.num_hashes = num_hashes
        self.bit_array = [0] * size

    def add(self, item):
        for i in range(self.num_hashes):
            index = mmh3.hash(item, i) % self.size
            self.bit_array[index] = 1

    def contains(self, item):
        for i in range(self.num_hashes):
            index = mmh3.hash(item, i) % self.size
            if self.bit_array[index] == 0:
                return False
        return True
    
def check_password_uniqueness(bloom_filter: BloomFilter, passwords: list[str]) -> dict[str, bool]:
    """
    Перевіряє унікальність пароля за допомогою бітового масиву.

    Args:
        bloom_filter: об'єкт BloomFilter для перевірки
        passwords: список паролів для перевірки

    Returns:
        True, якщо всі паролі унікальні, False, якщо хоча б один вже існує
    """
    result: dict[str, bool] = {}
    
    for password in passwords:
        if bloom_filter.contains(password):
            result[password] = False
        else:
            result[password] = True
            bloom_filter.add(password)	
    return result

def main() -> None:
    # Ініціалізація фільтра Блума
    bloom = BloomFilter(size=1000, num_hashes=3)

    # Додавання існуючих паролів
    existing_passwords = ["password123", "admin123", "qwerty123"]
    for password in existing_passwords:
        bloom.add(password)

    # Перевірка нових паролів
    new_passwords_to_check = ["password123", "newpassword", "admin123", "guest"]
    results = check_password_uniqueness(bloom, new_passwords_to_check)

    # Виведення результатів
    for password, status in results.items():
        print(f"Пароль '{password}' - {'унікальний' if status else 'вже використаний'}.")

if __name__ == "__main__":
    main()