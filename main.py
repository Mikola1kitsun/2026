
from decorator import convert_to_tuple

@convert_to_tuple
def get_numbers():
    return [1, 2, 3, 4, 5]

result = get_numbers()

print("Результат:", result)
print("Тип даних:", type(result))
