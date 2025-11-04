from datetime import datetime


def parse_tmt_timestamp(stamp: str) -> datetime:
    return datetime.strptime(stamp, "%A, %B %d, %Y")

def parse_tg_timestamp(stamp: str) -> datetime:
    return datetime.strptime(stamp, "%A, %d.%m.%y")

def parse_dn_timestamp(stamp: str) -> datetime:
    return datetime.strptime(stamp, "%A, %d %B %Y")

formats = [parse_tmt_timestamp, parse_tg_timestamp, parse_dn_timestamp]

while True:
    date = str(input("Введите дату (введите 'q' чтобы выйти из программы):\n"))
    if date == "":
        continue
    if date == "q":
        exit(0)

    parsed_date = None
    for fmt in formats:
        try:
            parsed_date = fmt(date)
        except ValueError:
            continue

    if parsed_date is None:
        print("Неверный формат даты, попробуйте ещё раз")
        print()
        continue

    print(f"Введённая дата: {parsed_date}")
    print()