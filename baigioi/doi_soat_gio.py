def _order_copy(items):
    copied = items[:]
    for i in range(1, len(copied)):
        current = copied[i]
        j = i - 1
        while j >= 0 and copied[j] > current:
            copied[j + 1] = copied[j]
            j -= 1
        copied[j + 1] = current
    return copied


def same_items_v1(cart_a, cart_b):
    if len(cart_a) != len(cart_b):
        return False
    n = len(cart_b)
    used = [False] * n
    for item in cart_a:
        matched = False
        for j in range(n):
            if not used[j] and cart_b[j] == item:
                used[j] = True
                matched = True
                break
        if not matched:
            return False
    return True


def same_items_v2(cart_a, cart_b):
    if len(cart_a) != len(cart_b):
        return False
    copy_a = _order_copy(cart_a)
    copy_b = _order_copy(cart_b)
    for i in range(len(copy_a)):
        if copy_a[i] != copy_b[i]:
            return False
    return True


def compare_carts(cart_a, cart_b):
    len_a = len(cart_a)
    len_b = len(cart_b)
    if len_a != len_b:
        return f"Lệch số món: ứng dụng {len_a}, web {len_b}"
    if same_items_v2(cart_a, cart_b):
        return f"Khớp {len_a} món"
    return "Lệch món: cần đồng bộ lại"


if __name__ == "__main__":
    app = ["SKU203", "SKU101", "SKU101", "SKU450", "SKU377"]
    web = ["SKU101", "SKU377", "SKU203", "SKU450", "SKU101"]
    print(compare_carts(app, web), same_items_v1(app, web), same_items_v2(app, web))
    print(compare_carts(["SKU101", "SKU101", "SKU203"], ["SKU101", "SKU203", "SKU203"]))
    print(compare_carts(app, web[:4]))
    print(compare_carts([], []))
    print("Giỏ ứng dụng:", app)
