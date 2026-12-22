# Đề xuất và phân tích giải pháp: đối soát giỏ hàng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `same_items_v1(cart_a, cart_b)` | `cart_a`, `cart_b`: `list[str]` (hai danh sách mã món trên ứng dụng và trên web) | `bool`: `True` nếu hai giỏ chứa cùng tập món với đúng số lần xuất hiện của từng mã; `False` nếu lệch | • **Bẫy 1 (khác thứ tự):** vẫn trả `True`.<br>• **Bẫy 2 (cùng các mã nhưng khác số lần như `["A","A","B"]` và `["A","B","B"]`):** mảng `used` đánh dấu từng vị trí đã ghép nên trả `False` chính xác.<br>• **Bẫy 3 (rỗng / lệch độ dài):** `([], [])` → `True`; khác độ dài → trả `False` ngay trong $O(1)$.<br>• **Bẫy 4:** chỉ đọc hai giỏ, không sửa giỏ gốc. |
| `same_items_v2(cart_a, cart_b)` | `cart_a`, `cart_b`: `list[str]` | `bool`: kết quả `True`/`False` giống hệt `same_items_v1` trên mọi đầu vào | Xử lý đúng cả **Bẫy 1, 2, 3, 4** (nhờ sắp xếp trên hai bản sao `cart_a[:]`, `cart_b[:]`), và ở **Bẫy 5** (hai giỏ 3.000 món gần xếp theo mã) chạy trong thời gian tuyến tính $O(n)$. |
| `compare_carts(cart_a, cart_b)` | `cart_a`, `cart_b`: `list[str]` | `str`: `"Khớp <n> món"` nếu khớp; `"Lệch món: cần đồng bộ lại"` nếu cùng số món nhưng lệch mã/số lần; `"Lệch số món: ứng dụng <a>, web <b>"` nếu khác độ dài | • **Bẫy 3:** hai giỏ rỗng trả `"Khớp 0 món"`; khác độ dài báo ngay `"Lệch số món: ứng dụng ..., web ..."` trong $O(1)$.<br>• **Bẫy 4:** giữ nguyên thứ tự gốc của `cart_a`, `cart_b`.<br>• **Bẫy 5 (20 lần gọi trên giỏ 3.000 món gần xếp theo mã):** dùng `same_items_v2` nên hoàn thành trong **`10.23 ms`** (< 1 giây). |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước, lưu đồ

- **Ý tưởng:** Đối chiếu ghép cặp 1–1 trực tiếp bằng mảng đánh dấu `used` (`same_items_v1`). Sau khi kiểm tra hai giỏ cùng độ dài $n$, ta tạo mảng `used = [False] * n` cho `cart_b`; với từng món trong `cart_a`, ta quét tìm vị trí `j` đầu tiên trong `cart_b` chưa được đánh dấu (`not used[j]`) mà có mã trùng để đánh dấu `used[j] = True`. Nếu có bất kỳ món nào không tìm được vị trí chưa dùng tương ứng trong `cart_b` thì kết luận hai giỏ lệch ngay.
- **Minh họa trên ví dụ kịch bản (`app = ["SKU203", "SKU101", "SKU101", "SKU450", "SKU377"]`, `web = ["SKU101", "SKU377", "SKU203", "SKU450", "SKU101"]`):**
  - `used` ban đầu: `[False, False, False, False, False]`.
  - `"SKU203"` khớp `web[2]` → `used = [F, F, T, F, F]`.
  - `"SKU101"` lần 1 khớp `web[0]` → `used = [T, F, T, F, F]`.
  - `"SKU101"` lần 2 bỏ qua `web[0]` (đã `True`), khớp `web[4]` → `used = [T, F, T, F, T]`.
  - `"SKU450"` khớp `web[3]`, `"SKU377"` khớp `web[1]` → `used = [T, T, T, T, T]` → trả về `True`.
- **Giải thuật từng bước:**
  - **B1:** Nếu `len(cart_a) != len(cart_b)`, trả về `False`.
  - **B2:** Đặt `n = len(cart_b)`, khởi tạo `used = [False] * n`.
  - **B3:** Lặp qua từng `item` trong `cart_a`:
    - Đặt `matched = False`.
    - Duyệt `j` từ `0` đến `n - 1`: nếu `not used[j]` và `cart_b[j] == item` thì gán `used[j] = True`, `matched = True`, thoát vòng `j`.
    - Nếu `not matched`, trả về `False`.
  - **B4:** Kết thúc vòng lặp ngoài (mọi món đều ghép cặp thành công), trả về `True`.

```mermaid
flowchart TD
    S1(["Bắt đầu same_items_v1(cart_a, cart_b)"]) --> C1{"len(cart_a) == len(cart_b)?"}
    C1 -- "Sai" --> RetF1(["Trả về False"])
    C1 -- "Đúng" --> Init1["n = len(cart_b)<br/>used = [False] * n<br/>i = 0"]
    Init1 --> Outer{"i < n?"}
    Outer -- "Sai (hết cart_a)" --> RetT1(["Trả về True"])
    Outer -- "Đúng" --> InnerInit["j = 0, matched = False"]
    InnerInit --> Inner{"j < n?"}
    Inner -- "Đúng" --> CheckMatch{"not used[j] và<br/>cart_b[j] == cart_a[i]?"}
    CheckMatch -- "Đúng" --> Mark["used[j] = True<br/>matched = True"]
    CheckMatch -- "Sai" --> NextJ["j = j + 1"] --> Inner
    Mark --> CheckFound{"matched == True?"}
    Inner -- "Sai (hết cart_b)" --> CheckFound
    CheckFound -- "Sai" --> RetF2(["Trả về False"])
    CheckFound -- "Đúng" --> NextI["i = i + 1"] --> Outer
```

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước, lưu đồ

- **Ý tưởng:** Sao chép hai giỏ rồi chuẩn hóa thứ tự bằng thuật toán **Insertion Sort** (`same_items_v2`). Vì hai giỏ có cùng tập món và cùng số lần xuất hiện khi và chỉ khi hai bản đã sắp xếp theo mã của chúng giống hệt nhau ở mọi chỉ số, ta tạo hai bản sao `copy_a`, `copy_b`, sắp xếp tăng dần từng bản bằng Insertion Sort rồi so sánh tuần tự `copy_a[i] == copy_b[i]`. Đặc biệt, Insertion Sort có tính **thích nghi (adaptive)** nên đạt $O(n)$ trên các giỏ gần như đã xếp theo mã.
- **Minh họa trên ví dụ kịch bản:**
  - `copy_a` từ `["SKU203", "SKU101", "SKU101", "SKU450", "SKU377"]` sau Insertion Sort → `["SKU101", "SKU101", "SKU203", "SKU377", "SKU450"]`.
  - `copy_b` từ `["SKU101", "SKU377", "SKU203", "SKU450", "SKU101"]` sau Insertion Sort → `["SKU101", "SKU101", "SKU203", "SKU377", "SKU450"]`.
  - So sánh từng vị trí `i = 0..4`: tất cả đều bằng nhau → trả về `True` (hai giỏ gốc `app`, `web` giữ nguyên không đổi).
- **Giải thuật từng bước:**
  - **B1:** Nếu `len(cart_a) != len(cart_b)`, trả về `False`.
  - **B2:** Tạo bản chép `copy_a = cart_a[:]`, `copy_b = cart_b[:]`.
  - **B3:** Sắp xếp `copy_a` và `copy_b` tăng dần bằng Insertion Sort: với `i` từ `1` đến `n - 1`, lưu `current = copied[i]`, lùi `j` từ `i - 1` về `0` và dịch phải `copied[j]` chừng nào `copied[j] > current`, rồi đặt `copied[j + 1] = current`.
  - **B4:** Duyệt `i` từ `0` đến `n - 1`: nếu `copy_a[i] != copy_b[i]` trả về `False`. Hết vòng lặp trả về `True`.

```mermaid
flowchart TD
    S2(["Bắt đầu same_items_v2(cart_a, cart_b)"]) --> C2{"len(cart_a) == len(cart_b)?"}
    C2 -- "Sai" --> RetF(["Trả về False"])
    C2 -- "Đúng" --> Copy["copy_a = cart_a[:]<br/>copy_b = cart_b[:]"]
    Copy --> SortA["Sắp xếp copy_a bằng Insertion Sort"]
    SortA --> SortB["Sắp xếp copy_b bằng Insertion Sort"]
    SortB --> LoopInit["i = 0, n = len(copy_a)"]
    LoopInit --> Loop{"i < n?"}
    Loop -- "Sai" --> RetT(["Trả về True"])
    Loop -- "Đúng" --> Cmp{"copy_a[i] != copy_b[i]?"}
    Cmp -- "Đúng (Lệch)" --> RetF2(["Trả về False"])
    Cmp -- "Sai (Khớp)" --> Next["i = i + 1"] --> Loop
```

## 4. Số phép so sánh và số đo

Quy ước đếm trên hai giỏ khớp có $n$ món (mỗi mã lặp 2 lần; loại "Gần xếp theo mã" chỉ hoán vị 1 cặp kề nhau `b[10] ↔ b[11]`; loại "Xáo trộn" dùng `random.Random(1500 + n)` cố định):
- Với **GP1**, ghi rõ cả số phép so sánh mã món (`cart_b[j] == item` khi `not used[j]`) và tổng số bước kiểm tra vòng trong (`not used[j]`, vì vòng trong vẫn phải lướt qua các ô đã đánh dấu `True` phía trước!).
- Với **GP2**, ghi tổng số phép so sánh mã món của 2 lần Insertion Sort cộng vòng đối chiếu cuối.

| Loại giỏ | n | Giải pháp 1 (so sánh mã / bước vòng lặp / thời gian) | Giải pháp 2 (so sánh mã / thời gian) |
|---|---|---|---|
| **Gần xếp theo mã** | `500` | `500` so sánh mã (`125.250` bước kiểm tra `used`) — **`2.486 ms`** | `1.498` so sánh mã — **`0.080 ms`** |
| **Gần xếp theo mã** | `1000` | `1.000` so sánh mã (`500.500` bước kiểm tra `used`) — **`7.012 ms`** | `2.998` so sánh mã — **`0.172 ms`** |
| **Gần xếp theo mã** | `2000` | `2.000` so sánh mã (`2.001.000` bước kiểm tra `used`) — **`29.677 ms`** | `5.998` so sánh mã — **`0.369 ms`** *(nhanh hơn **80.4×**)* |
| **Xáo trộn** | `500` | `46.120` so sánh mã (`125.250` bước vòng lặp) — **`2.454 ms`** | `125.950` so sánh mã — **`7.804 ms`** |
| **Xáo trộn** | `1000` | `193.198` so sánh mã (`500.500` bước vòng lặp) — **`10.821 ms`** | `507.825` so sánh mã — **`31.586 ms`** |
| **Xáo trộn** | `2000` | `796.343` so sánh mã (`2.001.000` bước vòng lặp) — **`45.304 ms`** | `2.004.486` so sánh mã — **`129.434 ms`** |

*(Kiểm chứng Bẫy 5 — 20 lần gọi trên giỏ 3.000 món gần xếp theo mã: **Giải pháp 2 đạt `10.23 ms`** < 1.000 ms; **Giải pháp 1 mất `1.421,76 ms`** > 1.000 ms, không đạt yêu cầu thời gian.)*

Phiên bản Python, máy đo: **Python 3.14.7** trên **Windows 11 64-bit (Build 26300)**, CPU **12th Gen Intel(R) Core(TM) i5-12450H**.

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 (`same_items_v1` — Mảng đánh dấu `used`) | Giải pháp 2 (`same_items_v2` — Bản sao + Insertion Sort) |
|---|---|---|
| **Thời gian (Big-O)** | • Khác độ dài hoặc lệch ngay món đầu: **$O(1)$ – $O(n)$**.<br>• Khi hai giỏ **khớp** (kể cả đã xếp sẵn!): luôn tốn **$\Theta(n^2)$** bước lặp ($\frac{n(n+1)}{2}$ lần kiểm tra `used[j]`) và xấu nhất **$O(n^2)$**. | • **Tốt nhất / gần xếp theo mã:** **$O(n)$** ($\approx 3n$ phép so sánh).<br>• **Xấu nhất** (ngược thứ tự / xáo trộn ngẫu nhiên): **$O(n^2)$**. |
| **Bộ nhớ phụ (Big-O)** | **$O(n)$** nhỏ hơn (chỉ 1 mảng boolean `used` dài $n$) | **$O(n)$** lớn hơn khoảng gấp đôi (2 mảng bản sao `copy_a`, `copy_b` dài $n$) |
| **Kết quả đo** | Gần xếp $n=2000$: `29.68 ms` (chậm); Xáo trộn $n=2000$: `45.30 ms`; Bẫy 5 ($3000 \times 20$): `1421.8 ms` (**quá hạn 1s**) | Gần xếp $n=2000$: **`0.37 ms`** (nhanh gấp 80 lần GP1); Xáo trộn $n=2000$: `129.43 ms`; Bẫy 5 ($3000 \times 20$): **`10.23 ms`** (**đạt dư dả**) |
| **Dễ đọc, dễ bảo trì** | Dễ hiểu trực diện, gọn trong 1 hàm không cần hàm phụ | Tách bạch rõ ràng thành hàm sắp xếp bản sao `_order_copy` và vòng so sánh tuyến tính, rất dễ kiểm chứng tính đúng đắn |
| **Phù hợp bối cảnh** | **Không phù hợp** với kho Lazada vì phần lớn giỏ đồng bộ đều khớp và gần xếp sẵn theo mã nhưng GP1 vẫn tốn $\Theta(n^2)$ bước quét `used` | **Rất phù hợp** với bối cảnh giỏ sỉ Lazada đã được hệ thống kho gom gần theo mã, giúp hàng triệu lượt đối soát trước giờ sale chạy ở tốc độ tuyến tính $O(n)$ |

## 6. Lựa chọn và lý do

- **Giải pháp chọn cho `compare_carts`:** Chọn **Giải pháp 2 (`same_items_v2` — Bản sao + Insertion Sort)** vì:
  1. Trong nghiệp vụ thực tế của Lazada, hệ thống kho đã gom món theo mã nên đa số giỏ lớn **gần như đã được sắp xếp** và đa số cặp giỏ đồng bộ đều **khớp nhau**. Trên dữ liệu này, Insertion Sort chỉ mất $\approx n$ phép so sánh mỗi giỏ ($O(n)$), nhanh hơn Giải pháp 1 tới **80,4 lần** ở $n=2.000$ và giúp 20 lần đối soát giỏ 3.000 món hoàn thành chỉ trong **`10.23 ms`** (trong khi Giải pháp 1 mất `1.42 giây`, vượt quá ngưỡng 1 giây gây ùn hàng chờ thanh toán).
  2. Hai bản sao `copy_a`, `copy_b` chỉ tốn bộ nhớ phụ $O(n)$ rất nhỏ (vài chục KB cho 3.000 mã) và đảm bảo tuyệt đối không làm xáo trộn thứ tự giỏ gốc của khách.
- **Nếu giỏ luôn bị xáo trộn ngẫu nhiên, lựa chọn có đổi không?**
  - **Trong phạm vi hai giải pháp của bài (chỉ dùng kiến thức đến Buổi 15):** Lựa chọn **CÓ đổi sang Giải pháp 1 (`same_items_v1`)**. Số đo thực tế ở mục 4 cho thấy khi giỏ luôn xáo trộn ngẫu nhiên ($n = 2.000$), cả hai đều có độ phức tạp $O(n^2)$ nhưng Giải pháp 1 chạy nhanh hơn gần **2,86 lần** (`45.3 ms` so với `129.4 ms`) vì chỉ cần ~`796k` phép so sánh mã và không tốn hàng triệu phép gán dịch chuyển phần tử trên hai mảng như Insertion Sort; hơn nữa khi hai giỏ bị lệch món, Giải pháp 1 dừng ngay tại món lệch đầu tiên mà không phải xếp xong cả hai giỏ.
  - **Trong thực tế sản xuất (khi được dùng đầy đủ cấu trúc dữ liệu các buổi khác):** Nếu giỏ luôn xáo trộn và có hàng nghìn món, ta sẽ thay cả hai bằng bảng băm đếm tần suất (`dict` mã → số lần) với thời gian **$O(n)$** trong mọi thứ tự, hoặc dùng thuật toán sắp xếp **$O(n \log n)$** (Merge Sort / Timsort).

## 7. Chạy tay

Chạy tay cặp giỏ ở dòng thứ hai của kịch bản:
`cart_a = ["SKU101", "SKU101", "SKU203"]`, `cart_b = ["SKU101", "SKU203", "SKU203"]` (cùng độ dài `n = 3` → đi vào hàm đối soát):

### 7.1. Chạy tay Giải pháp 1 (`same_items_v1`)

| Bước | Món đang xét ở `cart_a` | Quá trình duyệt `cart_b` và kiểm tra `used` | Trạng thái mảng `used` sau bước | Số phép so sánh mã lũy kế |
|---|---|---|---|---|
| Khởi tạo | — | `len(cart_a) == len(cart_b) == 3` | `[False, False, False]` | `0` |
| 1 | `cart_a[0] = "SKU101"` | • `j = 0`: `used[0]` là `False` → **So sánh #1:** `cart_b[0] == "SKU101"` (`"SKU101" == "SKU101"` → **Đúng**) → đánh dấu `used[0] = True`, `break` | `[True, False, False]` | `1` |
| 2 | `cart_a[1] = "SKU101"` | • `j = 0`: `used[0]` là `True` → bỏ qua<br>• `j = 1`: `used[1]` là `False` → **So sánh #2:** `"SKU203" == "SKU101"` (**Sai**)<br>• `j = 2`: `used[2]` là `False` → **So sánh #3:** `"SKU203" == "SKU101"` (**Sai**)<br>→ Hết vòng `j`, `matched = False` → **Dừng ngay, trả về `False`** | `[True, False, False]` | **`3`** *(kèm `4` lần kiểm tra `not used[j]`)* |

### 7.2. Chạy tay Giải pháp 2 (`same_items_v2`)

| Giai đoạn | Thao tác chi tiết | Dữ liệu trung gian (`copy_a`, `copy_b`) | Số phép so sánh mã lũy kế |
|---|---|---|---|
| Sao chép | `copy_a = cart_a[:]`, `copy_b = cart_b[:]` | `copy_a = ["SKU101", "SKU101", "SKU203"]`<br>`copy_b = ["SKU101", "SKU203", "SKU203"]` | `0` |
| Xếp `copy_a` | • `i = 1` (`current = "SKU101"`): **So sánh #1** `copy_a[0] > "SKU101"` (`"SKU101" > "SKU101"` → Sai) → dừng<br>• `i = 2` (`current = "SKU203"`): **So sánh #2** `copy_a[1] > "SKU203"` (`"SKU101" > "SKU203"` → Sai) → dừng | `copy_a = ["SKU101", "SKU101", "SKU203"]` | `2` |
| Xếp `copy_b` | • `i = 1` (`current = "SKU203"`): **So sánh #3** `copy_b[0] > "SKU203"` (`"SKU101" > "SKU203"` → Sai) → dừng<br>• `i = 2` (`current = "SKU203"`): **So sánh #4** `copy_b[1] > "SKU203"` (`"SKU203" > "SKU203"` → Sai) → dừng | `copy_b = ["SKU101", "SKU203", "SKU203"]` | `4` |
| Đối chiếu | • `i = 0`: **So sánh #5** `copy_a[0] != copy_b[0]` (`"SKU101" != "SKU101"` → Sai, khớp)<br>• `i = 1`: **So sánh #6** `copy_a[1] != copy_b[1]` (`"SKU101" != "SKU203"` → **Đúng, lệch!**) → **Dừng ngay, trả về `False`** | Kết luận `compare_carts` trả `"Lệch món: cần đồng bộ lại"` | **`6`** |
