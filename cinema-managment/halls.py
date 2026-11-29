def add_hall(halls):
    name = input("Введите название зала: ").strip()
    if name == "":
        print("Ошибка: название зала не должно быть пустым")
        return

    try:
        rows = int(input("Введите количество рядов: "))
        seats = int(input("Введите количество мест в каждом ряду: "))
    except ValueError:
        print("Ошибка: введите число")
        return

    if rows <= 0 or seats <= 0:
        print("Ошибка: количество рядов и мест должно быть положительным числом")
        return

    hall_id = len(halls) + 1
    hall = {
        "id": hall_id,
        "name": name,
        "rows": rows,
        "seats_per_row": seats
    }
    halls.append(hall)
    print(f"Зал '{name}' добавлен!")

def show_halls(halls):
    if len(halls) == 0:
        print("Залов пока нет")
        return

    print("Список залов:")
    for h in halls:
        total = h["rows"] * h["seats_per_row"]
        print(f'{h["id"]}. {h["name"]} - рядов: {h["rows"]}, мест в ряду: {h["seats_per_row"]}, вместимость: {total}')


halls = []
add_hall(halls)
show_halls(halls)
