def find_staff(staff, code):
    code = code.strip().upper()

    for item in staff:
        if item[0].upper() == code:
            return item

    return None

def add_sales(staff, code, amount_text):
    code = code.strip().upper()
    item = find_staff(staff, code)

    if item is None:
        raise ValueError(f"Không có nhân viên {code}")

    amount = parse_positive(
        amount_text,
        "Doanh số phải là số nguyên dương"
    )

    item[2] += amount
    return item

def remove_staff(staff, code):
    item = find_staff(staff, code)

    if item is None:
        code = code.strip().upper()
        raise ValueError(f"Không có nhân viên {code}")

    staff.remove(item)
    return item

def ranking(staff):
    return sorted(staff, key=lambda item: item[2], reverse=True)

def best_and_worst(staff):
    if not staff:
        return None, None

    best = staff[0]
    worst = staff[0]

    for item in staff[1:]:
        if item[2] > best[2]:
            best = item

        if item[2] < worst[2]:
            worst = item

    return best, worst

def count_kpi(staff, threshold_text):
    threshold = parse_positive(
        threshold_text,
        "Ngưỡng KPI phải là số nguyên dương"
    )

    count = 0

    for item in staff:
        if item[2] >= threshold:
            count += 1

    return count

def average_sales(staff):
    if not staff:
        return None

    total = 0

    for item in staff:
        total += item[2]

    return total / len(staff)
