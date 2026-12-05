# Nội dung cốt lõi các chương: Học sâu (841457), lớp DCT123C3

> **Mục đích:** bản tóm tắt đủ để **học → hiểu → áp dụng**. Nội dung lấy từ đề cương và các bài giảng trên Google Classroom của lớp (slide DLxx, sách "DLCoBan" chương 1–7).
>
> **Mỗi chương gồm các mục sau:**
> - 🎯 **Mục tiêu**: học xong phải làm được gì.
> - 💡 **Hiểu bản chất**: giải thích bằng trực giác.
> - 📐 **Công thức**: những gì cần nhớ hoặc mang vào phòng thi.
> - ✏️ **Ví dụ tính tay**: các con số đã kiểm tra lại bằng code.
> - 🛠️ **Áp dụng**: quy trình hoặc code PyTorch ngắn.
> - ⚠️ **Lỗi hay gặp**.
> - ❓ **Tự kiểm tra**: câu hỏi kèm đáp án gọn.
>
> **Gợi ý thứ tự học:** 01 → 02 → 03 → 04 (nền tảng ML) · 05 → 06 → 07 → 08 (mạng nơ-ron) · 09 (huấn luyện tốt) · 10 (CNN) · 11 → 12 → 13 (chuỗi và ngôn ngữ) · 14–15 (thiết kế mạng).

---

## 0. Thông tin môn học và kỳ thi

**Cách tính điểm**

| Thành phần | Trọng số | Ghi chú |
|---|---|---|
| Chuyên cần | 10% | |
| Bài tập + giữa kỳ | 40% | Trên Classroom: **THI GIỮA KỲ (15%) = M01–M05**, **BÀI TẬP LỚN (15%) = BTL01–BTL03**, còn lại là BT hằng tuần |
| **Thi cuối kỳ** | **50%** | **Tự luận, được dùng tài liệu** |

**Đặc điểm đề cuối kỳ** (dựa trên đề năm cũ): khoảng 70% điểm là tính tay theo công thức, khoảng 30% là lý thuyết ngắn hoặc vẽ sơ đồ. Các dạng bài:
- CRISP-DM.
- Ma trận nhầm lẫn.
- Perceptron và đường biên.
- MLP dùng hàm bước, đồ thị tính toán.
- CNN: tính kích thước, tích chập và pooling tay, đếm tham số.
- Công thức RNN.

**Bảng đối chiếu chương**

| Chương (đề cương) | Chủ đề trên Classroom |
|---|---|
| 1. Giới thiệu học sâu | 01 → 04 |
| 2. Mạng nơ-ron nhân tạo | 05 → 08 |
| 3–4. Huấn luyện và tinh chỉnh mạng sâu | 09 |
| 5. CNN | 10 |
| 6. RNN | 11 → 13 |
| Ôn tập | 14 → 15 |

---

## 01: Tổng quan về học sâu

### 🎯 Mục tiêu
Định nghĩa được học máy và học sâu; phân biệt 4 loại học; biết khi nào nên dùng ML; nắm các mốc lịch sử chính.

### 💡 Hiểu bản chất
- **Lập trình truyền thống:** con người viết luật, máy chạy luật. Data + Program → Output.
- **Học máy:** con người đưa dữ liệu và đáp án, máy **tự tìm ra luật**. Data + Output → Program (mô hình).
- **Định nghĩa của Tom Mitchell:** một chương trình *học* nếu hiệu năng **P** trên tác vụ **T** tăng lên nhờ kinh nghiệm **E**.
  - Lọc spam: T = phân loại email; P = % email phân loại đúng; E = kho email đã gán nhãn.
  - Chơi cờ: T = chơi cờ; P = tỉ lệ thắng; E = các ván tự chơi với chính nó.
- **Học sâu** là học máy dùng **mạng nơ-ron nhiều tầng**. Mạng tự học đặc trưng theo tầng: pixel → cạnh → bộ phận → vật thể. Con người không phải tự thiết kế đặc trưng.
- **Mọi thuật toán ML có 3 thành phần:**
  1. **Biểu diễn** (representation): hàm có dạng gì, ví dụ tuyến tính, cây, mạng nơ-ron.
  2. **Tối ưu** (optimization): tìm tham số bằng cách nào, ví dụ gradient descent.
  3. **Đánh giá** (evaluation): đo tốt hay xấu bằng gì, ví dụ accuracy, MSE.

### 📐 Bốn loại học

| Loại | Dữ liệu | Ví dụ |
|---|---|---|
| Có giám sát | (x, y) có nhãn | Hồi quy giá nhà (y là số thực); phân lớp ung thư lành/ác (y là nhãn) |
| Không giám sát | chỉ có x | Phân cụm khách hàng, giảm chiều, tách nguồn âm thanh (ICA) |
| Bán giám sát | ít nhãn, nhiều dữ liệu không nhãn | Gán nhãn giả cho dữ liệu chưa nhãn |
| Tăng cường | trạng thái s, hành động a, phần thưởng r | Robot, chơi game; học một **policy** ánh xạ s → a |

### 🛠️ Khi nào nên dùng ML
- Con người không có chuyên môn (điều hướng trên sao Hỏa).
- Con người không giải thích được cách mình làm (nhận dạng giọng nói, chữ viết tay).
- Cần cá nhân hóa (gợi ý sản phẩm, y học cá nhân).
- Dữ liệu quá lớn để xử lý bằng tay (gen học).

**Không** dùng khi có công thức rõ ràng, ví dụ tính lương.

### 📜 Các mốc lịch sử nên nhớ
- **1943** McCulloch–Pitts: mô hình nơ-ron đầu tiên.
- **1958** Rosenblatt: Perceptron.
- **1969** Minsky & Papert: perceptron không học được **XOR** → "mùa đông AI".
- **1986** Rumelhart: lan truyền ngược (backpropagation), RNN.
- **1989–1998** LeCun: CNN, LeNet-5.
- **2010s** Deep learning bùng nổ nhờ dữ liệu lớn và GPU.

### ⚠️ Lỗi hay gặp
Nhầm "học không giám sát" với "không cần dữ liệu". Thực ra học không giám sát vẫn cần dữ liệu, chỉ là không cần nhãn.

### ❓ Tự kiểm tra
1. Xác định T, P, E cho bài toán xe tự lái. → T: lái xe trên đường cao tốc; P: quãng đường trung bình trước khi mắc lỗi; E: chuỗi ảnh và lệnh lái ghi từ người lái thật.
2. Dự đoán giá cổ phiếu ngày mai thuộc loại học nào? → Có giám sát, dạng hồi quy (thực chất là chuỗi thời gian).
3. Giả định i.i.d. là gì, và nếu bị vi phạm thì sao? → Dữ liệu train và test lấy độc lập từ cùng một phân phối. Nếu phân phối test khác train thì mô hình kém đi, cần dùng transfer learning hoặc thu thêm dữ liệu.

---

## 02: Quy trình máy học / học sâu

### 🎯 Mục tiêu
Hiểu học có giám sát là **xấp xỉ hàm**; nắm loss, overfitting, bias–variance; thuộc quy trình **train / validation / test** và **CRISP-DM**.

### 💡 Hiểu bản chất
- **Xấp xỉ hàm:**
  - Tồn tại một hàm thật y = f(x) mà ta không biết, và dữ liệu có thể có nhiễu.
  - Ta chọn một **không gian giả thuyết H** (ví dụ: mọi đường thẳng) rồi tìm **h ∈ H** sao cho h(x) ≈ y.
- **Hai mong muốn ngược nhau:**
  - **Khớp dữ liệu (consistency):** sai số trên dữ liệu train nhỏ.
  - **Đơn giản (simplicity):** ít tham số, để tổng quát hóa tốt trên dữ liệu mới.
  - Ví dụ khớp 6 điểm dữ liệu: đường ngang thì quá đơn giản; đa thức bậc 5 đi qua đúng cả 6 điểm nhưng "uốn éo", dự đoán điểm mới rất tệ. Đó là **overfitting**.
- **Bias – Variance:**
  - **Bias cao:** mô hình bị giới hạn quá mức, ví dụ dùng đường thẳng cho dữ liệu cong → **underfit**.
  - **Variance cao:** chỉ cần đổi dữ liệu một chút là mô hình thay đổi nhiều → **overfit**.
  - Hai thứ này đánh đổi với nhau. Cần chọn độ phức tạp vừa đủ.
- **Cách giữ mô hình đơn giản:**
  1. Giới hạn H (model bias), ví dụ chỉ dùng mô hình tuyến tính.
  2. Chọn bớt đặc trưng.
  3. **Regularization:** phạt độ phức tạp ngay trong hàm mục tiêu.

### 📐 Công thức
- **Loss cho hồi quy:** L1 = |y − ŷ|; L2 = (y − ŷ)².
- **Loss cho phân lớp:** 0/1 loss (đúng thì 0, sai thì 1); cross-entropy.
- **Empirical loss:** EmpLoss(h) = (1/|E|)·Σ L(y, h(x)). Chọn **h\* = argmin EmpLoss(h)**.
- **Có regularization:** h\* = argmin [EmpLoss(h) + λ·Complexity(h)].
- **Accuracy trên tập test T:** (1/|T|)·Σ 1[h(x) = y] = 1 − EmpLoss₀/₁.
- **Hồi quy tuyến tính:** ŷ = Xw; L(w) = ‖Xw − y‖².
  - Gradient: ∇L = 2Xᵀ(Xw − y).
  - Nghiệm đóng: **w\* = (XᵀX)⁻¹Xᵀy**.
  - Hoặc lặp gradient descent: w ← w − α∇L.

### ✏️ Ví dụ: quy trình chọn mô hình
Có 1000 mẫu, cần chọn bậc đa thức M ∈ {1, 3, 9}.
1. Tách **test 20%** (200 mẫu) và cất đi, không đụng đến.
2. Từ 800 mẫu còn lại, tách **validation 20%** (160 mẫu); còn 640 mẫu để train.
3. Huấn luyện ba mô hình M = 1, 3, 9 trên 640 mẫu.
4. Đo lỗi trên validation, giả sử được: M = 1 → 0.40; M = 3 → 0.12; M = 9 → 0.55. Chọn **M = 3**.
5. Huấn luyện lại M = 3 trên cả 800 mẫu (train + validation).
6. Đo trên test **đúng một lần** và báo cáo con số đó.

### 🛠️ Áp dụng
- **Baseline trước tiên:**
  - Weak baseline: luôn đoán lớp phổ biến nhất. Nếu 66% email là "ham" thì bộ phân lớp đạt 68% chỉ tốt hơn rất ít.
  - Strong baseline: kết quả tốt nhất đã được công bố.
- **Learning curve:** càng nhiều dữ liệu thì accuracy càng tăng, rồi bão hòa. Không thể vượt **Bayes error**, tức lỗi tối thiểu do bản chất dữ liệu.
- **Các họ mô hình có giám sát:** hồi quy tuyến tính, Naive Bayes, cây quyết định, kNN. Cả ba mô hình sau đều cố gắng xấp xỉ bộ phân lớp Bayes: h(x) = argmax_y P(y | x).
- **Feature engineering:** thêm đặc trưng dẫn xuất (x₁x₂, x², ln x); dùng embedding cho từ. Mạng sâu thì tự học đặc trưng (end-to-end).
- **CRISP-DM (6 bước):**

  | # | Bước | Làm gì |
  |---|---|---|
  | 1 | Business Understanding | Mục tiêu kinh doanh → mục tiêu ML, tiêu chí thành công |
  | 2 | **Data Understanding** | Thu thập, mô tả, khám phá (EDA), kiểm tra chất lượng |
  | 3 | **Data Preparation** | Làm sạch, chọn và biến đổi đặc trưng, mã hóa, chuẩn hóa, chia tập. Tốn thời gian nhất |
  | 4 | Modeling | Chọn thuật toán, huấn luyện, tinh chỉnh (có thể quay lại bước 3) |
  | 5 | Evaluation | Đánh giá theo mục tiêu kinh doanh → triển khai hay lặp lại |
  | 6 | Deployment | Đưa vào sử dụng, giám sát, bảo trì |

  Hai cặp bước lặp qua lại: 1 ↔ 2 và 3 ↔ 4. Vòng ngoài thể hiện cả quy trình được lặp lại.

### ⚠️ Lỗi hay gặp
- Dùng tập test để chọn siêu tham số. Khi đó con số trên test bị "lạc quan giả".
- Báo accuracy cao trên dữ liệu mất cân bằng lớp mà không so với baseline.

### ❓ Tự kiểm tra
1. Vì sao cần validation, không chỉ train và test? → Để chọn siêu tham số mà không "nhìn trộm" tập test. Như vậy test vẫn là ước lượng trung thực của lỗi tổng quát.
2. Mô hình có lỗi train 1% và lỗi validation 30% đang bị gì? → Overfit (variance cao). Cách xử lý: thêm dữ liệu, regularization, giảm độ phức tạp, early stopping.
3. Kể tên và nêu vai trò của bước (a) và (b) trong CRISP-DM. → Data Understanding và Data Preparation (xem bảng trên).

---

## 03: EDA và tiền xử lý dữ liệu

### 🎯 Mục tiêu
Nhận biết kiểu thuộc tính và kiểu tập dữ liệu; phát hiện và xử lý dữ liệu "bẩn"; biết chuẩn hóa, giảm chiều, tính khoảng cách và độ tương đồng; đọc được thống kê mô tả.

### 💡 Hiểu bản chất
- "Garbage in, garbage out": mô hình chỉ tốt bằng dữ liệu đưa vào nó. EDA giúp **hiểu dữ liệu trước khi mô hình hóa**: phân bố ra sao, có giá trị thiếu không, có ngoại lai không, các biến tương quan thế nào.
- **Thang đo quyết định phép toán được phép dùng.** Ví dụ không thể lấy trung bình của mã bưu điện, vì đó là thuộc tính định danh (nominal).

### 📐 Kiểu thuộc tính

| Thang | Phép toán | Thống kê dùng được | Ví dụ |
|---|---|---|---|
| Nominal (định danh) | =, ≠ | mode, entropy, χ² | màu mắt, mã sinh viên |
| Ordinal (thứ bậc) | thêm <, > | median, percentile, tương quan hạng | xếp loại A/B/C, cao/vừa/thấp |
| Interval (khoảng) | thêm +, − | mean, std, Pearson, t-test | °C, ngày tháng |
| Ratio (tỉ lệ) | thêm ×, ÷ | geometric mean, % thay đổi | Kelvin, tuổi, tiền, độ dài |

Ngoài ra chia thành **rời rạc** (đếm được, nhị phân là trường hợp riêng) và **liên tục** (số thực).

### 📐 Kiểu tập dữ liệu
- **Record:** data matrix (bảng số); document (vector đếm từ); transaction (giỏ hàng).
- **Graph:** mạng web, phân tử.
- **Ordered:** chuỗi, chuỗi thời gian, dữ liệu không gian – thời gian, chuỗi gen.

### 📐 Chất lượng dữ liệu và cách xử lý

| Vấn đề | Cách xử lý |
|---|---|
| Nhiễu | Thu thập dữ liệu sạch hơn, lọc nhiễu |
| Ngoại lai (outlier) | Phát hiện bằng thống kê (IQR, z-score); xóa hoặc đánh dấu là thiếu |
| Thiếu giá trị | Xóa dòng; xóa cột; bỏ qua; **điền khuyết (imputation)** bằng mean / median / mode / kNN / IterativeImputer |
| Trùng lặp | Khử trùng (dedup), thường gặp khi gộp nhiều nguồn |

### 📐 Tiền xử lý
- **Aggregation:** gộp dữ liệu (ngày → tháng; thành phố → tỉnh). Giảm kích thước, dữ liệu ổn định hơn.
- **Sampling:** có hoặc không hoàn lại; ngẫu nhiên đơn giản; **phân tầng (stratified)**, giữ đúng tỉ lệ các lớp.
- **Curse of dimensionality:** số chiều tăng thì không gian rộng theo hàm mũ, mật độ dữ liệu tiến về 0, mọi điểm gần như cách đều nhau, nên khoảng cách mất ý nghĩa.
- **Giảm chiều:** PCA (chiếu lên các hướng có phương sai lớn nhất, dùng vector riêng của ma trận hiệp phương sai hoặc SVD); ISOMAP; t-SNE (dùng để trực quan hóa); autoencoder.
- **Chọn đặc trưng:**
  - Embedded (cây quyết định, L1 tự chọn).
  - Filter (lọc trước, ví dụ bỏ các cột tương quan cao).
  - Wrapper (thử các tập con với chính mô hình).
  - Brute-force.
- **Tạo đặc trưng:** trích xuất theo lĩnh vực; kết hợp (ví dụ BMI = cân nặng / chiều cao²); chuyển không gian (Fourier).
- **Rời rạc hóa:** chia khoảng đều, chia theo tần suất đều, k-means. **Nhị phân hóa** / **one-hot** cho biến phân loại.
- **Chuẩn hóa:**
  - z-score: **x' = (x − x̄)/s**, đưa dữ liệu về quanh [−3, 3].
  - min-max: x' = (x − min)/(max − min), đưa về [0, 1].

### 📐 Khoảng cách và độ tương đồng
- **Minkowski:** d = (Σ|pₖ − qₖ|ʳ)^(1/r).
  - r = 1: Manhattan (L1).
  - r = 2: Euclid (L2).
  - r = ∞: Chebyshev (lấy hiệu lớn nhất).
- **Cosine:** cos(A, B) = A·B / (‖A‖‖B‖). Chỉ quan tâm hướng, không quan tâm độ dài, nên rất hợp để so sánh văn bản.
- **Vector nhị phân:**
  - SMC = (f₁₁ + f₀₀)/tổng.
  - Jaccard = f₁₁/(f₀₁ + f₁₀ + f₁₁). **Jaccard bỏ qua các cặp 0-0.**
- **Tính chất của một metric:** không âm và d = 0 ⇔ p = q; đối xứng; bất đẳng thức tam giác.
- **Thống kê mô tả:**
  - Vị trí: mean (nhạy với ngoại lai), **median** (bền với ngoại lai), mode.
  - Độ phân tán: range, variance/std, **IQR = Q3 − Q1** (bền với ngoại lai), percentile.
  - Quan hệ giữa hai biến: Pearson r = cov(p, q)/(sd_p·sd_q), chỉ đo quan hệ **tuyến tính**.

### ✏️ Ví dụ tính tay (bài tập trong slide)
A = (2, 1), B = (4, 3), C = (1, 1).
- **Euclid:** d(A, C) = √(1² + 0²) = **1**; d(A, B) = √(2² + 2²) = **2.828**.
- **Manhattan:** d(A, C) = 1 + 0 = **1**; d(A, B) = 2 + 2 = **4**.
- **Cosine:**
  - cos(A, C) = (2·1 + 1·1)/(√5·√2) = 3/3.162 = **0.949**.
  - cos(A, B) = (8 + 3)/(√5·5) = 11/11.18 = **0.984**.
  - Nhận xét: theo khoảng cách thì A gần C hơn, nhưng theo hướng thì A gần B hơn. Chọn độ đo nào là tùy bài toán.
- **Jaccard và SMC:** p = 1000000000, q = 0000001001 → f₀₁ = 2, f₁₀ = 1, f₀₀ = 7, f₁₁ = 0.
  - SMC = 7/10 = **0.7**.
  - Jaccard = 0/3 = **0**.
- **z-score:** x = [2, 4, 6] → x̄ = 4, s = 2 → x' = **[−1, 0, 1]**.

### 🛠️ Áp dụng (pandas / sklearn)
```python
df.info(); df.describe(); df.isna().sum()            # tổng quan, thiếu dữ liệu
df['col'].fillna(df['col'].median(), inplace=True)   # điền khuyết
X = pd.get_dummies(df, columns=['cat'])              # one-hot
from sklearn.preprocessing import StandardScaler
sc = StandardScaler().fit(X_train)                   # CHỈ fit trên train
X_train, X_test = sc.transform(X_train), sc.transform(X_test)
```

### ⚠️ Lỗi hay gặp
- **Rò rỉ dữ liệu:** tính mean/std trên toàn bộ dữ liệu rồi mới chia tập. Đúng phải là fit trên train, rồi chỉ transform validation và test.
- Tính khoảng cách khi chưa chuẩn hóa, làm biến có thang lớn (ví dụ thu nhập) lấn át các biến khác.
- Mã hóa biến định danh thành số 0, 1, 2, … rồi dùng như số liên tục. Đúng phải là one-hot.

### ❓ Tự kiểm tra
1. Nhiệt độ °C thuộc thang nào, và vì sao không nói "20°C nóng gấp đôi 10°C"? → Interval. Số 0 không phải "không có nhiệt", nên phép chia không có ý nghĩa.
2. Khi nào dùng median thay mean? → Khi dữ liệu có ngoại lai hoặc phân phối lệch.
3. Vì sao Jaccard hợp với dữ liệu giỏ hàng? → Vì các cặp 0-0 (hai khách cùng không mua món gì đó) không mang thông tin.

---

## 04: Huấn luyện và đánh giá mô hình

### 🎯 Mục tiêu
Nhận diện under/overfitting; tính thành thạo **ma trận nhầm lẫn** và các chỉ số; hiểu ROC/AUC, k-fold, khoảng tin cậy của accuracy.

### 💡 Hiểu bản chất
- **Lỗi train (resubstitution error)** luôn lạc quan, vì mô hình đã "thấy" dữ liệu đó. Cái ta quan tâm là **lỗi tổng quát (generalization error)** trên dữ liệu mới.
- **Occam's Razor:** hai mô hình có lỗi tương đương thì chọn mô hình **đơn giản hơn**, vì mô hình phức tạp dễ "học thuộc" cả nhiễu.
- **Accuracy đánh lừa khi dữ liệu mất cân bằng lớp:** 9990 mẫu âm và 10 mẫu dương. Mô hình luôn đoán "âm" vẫn đạt 99.9% nhưng không bắt được mẫu dương nào. Khi đó phải dùng Precision / Recall / F1 / AUC.

### 📐 Công thức

|  | **Đoán Dương** | **Đoán Âm** |
|---|---|---|
| **Thật Dương** | TP | FN (bỏ sót, lỗi loại I theo slide) |
| **Thật Âm** | FP (báo nhầm, lỗi loại II) | TN |

- **Accuracy** = (TP + TN)/N.
- **Precision** = TP/(TP + FP): trong những mẫu mô hình báo dương, bao nhiêu là đúng.
- **Recall** (TPR, độ nhạy) = TP/(TP + FN): trong những mẫu thật sự dương, bắt được bao nhiêu.
- **F1** = 2PR/(P + R) = 2TP/(2TP + FP + FN).
- **FPR** = FP/(FP + TN).
- **Kappa** = (acc − acc_ngẫu_nhiên)/(1 − acc_ngẫu_nhiên): so với đoán ngẫu nhiên.
- **Cost:** Σ C(i|j)·số mẫu. Dùng khi các loại sai có giá khác nhau, ví dụ bỏ sót ung thư đắt hơn báo nhầm.
- **ROC:** vẽ TPR theo FPR khi thay đổi ngưỡng.
  - Điểm (0, 1) là lý tưởng; đường chéo là đoán ngẫu nhiên.
  - **AUC** = 1 là hoàn hảo; 0.5 là ngẫu nhiên.
- **Khoảng tin cậy của accuracy (Wald):** acc ± z_{α/2}·√(acc(1 − acc)/n), với z = 1.96 ở mức 95%.

### ✏️ Ví dụ tính tay
**1. Ma trận nhầm lẫn (mô hình M1 trong slide):** TP = 150, FN = 40, FP = 60, TN = 250 (N = 500).
- Accuracy = 400/500 = **0.80**.
- Precision = 150/210 = **0.714**.
- Recall = 150/190 = **0.789**.
- F1 = 300/400 = **0.75**.
- Với ma trận chi phí C(+|+) = −1, C(−|+) = 100, C(+|−) = 1, C(−|−) = 0:
  Cost = −150 + 40·100 + 60·1 + 0 = **3910**.

**2. Khoảng tin cậy:** acc = 0.8, n = 100 → 0.8 ± 1.96·√(0.16/100) = 0.8 ± 0.078 → **[0.722; 0.878]**.

**3. Đề cũ câu 1.2** (15 mẫu): TP = 6, FN = 3, FP = 4, TN = 2.
- Acc = 8/15 = 0.533; P = 0.6; R = 0.667; F1 = 0.632.

### 🛠️ Áp dụng
- **Holdout:** chia 80/20 ngẫu nhiên. **Tuyệt đối không cho mô hình nhìn tập test khi học.**
- **k-fold cross-validation:** chia dữ liệu thành k phần. Mỗi vòng giữ 1 phần để test, train trên k − 1 phần còn lại; lấy trung bình lỗi qua k vòng. Ước lượng ổn định hơn holdout, hợp khi ít dữ liệu.
- **Có siêu tham số:** train / validation (hoặc k-fold trên phần train) / test.
- **So sánh 2 mô hình:** khác biệt có ý nghĩa thống kê không? Dùng kiểm định trên hiệu hai accuracy.
```python
from sklearn.metrics import confusion_matrix, classification_report, roc_auc_score
print(confusion_matrix(y_true, y_pred)); print(classification_report(y_true, y_pred))
from sklearn.model_selection import cross_val_score
cross_val_score(model, X, y, cv=10).mean()
```

### ⚠️ Lỗi hay gặp
- Đặt sai vị trí FP và FN trong bảng. Quy ước: **hàng là thực tế, cột là dự đoán**.
- Báo F1 mà quên nói lớp nào là lớp dương.
- Dùng accuracy cho dữ liệu lệch lớp.

### ❓ Tự kiểm tra
1. Bài toán phát hiện gian lận thẻ tín dụng nên ưu tiên Precision hay Recall? → **Recall**, vì bỏ sót gian lận rất đắt. Nhưng vẫn phải kiểm soát Precision để không làm phiền khách hàng quá nhiều.
2. Hạ ngưỡng quyết định từ 0.5 xuống 0.3 thì sao? → Recall tăng, Precision giảm; trên đường ROC, điểm dịch lên phía trên bên phải.
3. Vì sao k-fold tốt hơn một lần holdout? → Mọi mẫu đều được dùng để test đúng một lần, và lấy trung bình nên phương sai của ước lượng nhỏ hơn.

---

## 05: Hồi quy tuyến tính và phân lớp tuyến tính

### 🎯 Mục tiêu
Ôn lại vector và ma trận; hiểu đường quyết định w·x = b; giải hồi quy tuyến tính bằng đạo hàm, bằng nghiệm đóng và bằng gradient descent; làm được bài Batch GD và SGD tính tay (M01, M03).

### 💡 Hiểu bản chất
- **Tích vô hướng:** a·b = ‖a‖‖b‖cos θ.
  - Dấu của w·x cho biết x nằm **cùng phía** với w (dương, góc nhỏ hơn 90°) hay **khác phía** (âm).
  - Vì vậy **w·x = b là một đường thẳng (siêu phẳng) chia đôi không gian**: w·x > b là lớp 1, w·x < b là lớp 2. Đây là nền tảng của perceptron.
- **Hồi quy:** tìm đường y = ax + b "đi gần" các điểm dữ liệu nhất, tức tổng bình phương sai số **nhỏ nhất** (bình phương tối thiểu).
- **Tìm cực tiểu:** loss là hàm bậc 2 (hình parabol) theo a và b. Cực tiểu nằm ở chỗ **đạo hàm bằng 0**.
- **Vì sao vẫn cần gradient descent:** nghiệm đóng phải nghịch đảo ma trận XᵀX. Với 10.000 đặc trưng thì đó là ma trận 10.000 × 10.000, quá tốn kém. Gradient descent chỉ cần đi từng bước ngược hướng gradient.

### 📐 Công thức
- **Hồi quy đơn biến** (bình phương tối thiểu):
  - **a = Σ(xᵢ − x̄)(yᵢ − ȳ) / Σ(xᵢ − x̄)²**
  - **b = ȳ − a·x̄**
- **Hệ số tương quan:** r = Σ(x − x̄)(y − ȳ)/√(Σ(x − x̄)²·Σ(y − ȳ)²), nằm trong [−1, 1].
- **Dạng ma trận:** **w = (XᵀX)⁻¹Xᵀy**. Ma trận X có thêm một cột toàn số 1 cho bias. (XᵀX)⁻¹Xᵀ gọi là giả nghịch đảo (pseudo-inverse).
- **Gradient descent cho MSE** (N mẫu, eᵢ = ŷᵢ − yᵢ):
  - ∂L/∂w = (2/N)Σeᵢxᵢ; ∂L/∂b = (2/N)Σeᵢ.
  - Cập nhật: w ← w − η·∂L/∂w.
- **SGD** (mỗi bước một mẫu, L = e²): ∂L/∂w = 2ex; ∂L/∂b = 2e.

### ✏️ Ví dụ tính tay
Dữ liệu (1, 3), (2, 5), (3, 7).

**1. Nghiệm đóng:** x̄ = 2, ȳ = 5.
- a = [(−1)(−2) + 0·0 + (1)(2)] / (1 + 0 + 1) = 4/2 = **2**.
- b = 5 − 2·2 = **1** → **y = 2x + 1** (khớp đúng 100%).

**2. Một bước Batch GD** (M01): w = b = 0, η = 0.01.
- e = (−3, −5, −7) → MSE = 83/3 = 27.667.
- ∂w = (2/3)(−3 − 10 − 21) = **−22.667**; ∂b = (2/3)(−15) = **−10**.
- Cập nhật: w = 0.2267, b = 0.1. MSE giảm xuống 21.87.

**3. SGD mẫu đầu tiên** (M03): e = −3 → ∂w = ∂b = −6 → w = b = 0.06.

### 🛠️ Áp dụng (PyTorch, theo DL05 – PyTorch Intro)
```python
import torch, torch.nn as nn
X = torch.tensor([[1.],[2.],[3.]]); y = torch.tensor([[3.],[5.],[7.]])
model = nn.Linear(1, 1); opt = torch.optim.SGD(model.parameters(), lr=0.05)
for epoch in range(2000):
    loss = nn.functional.mse_loss(model(X), y)
    opt.zero_grad(); loss.backward(); opt.step()
print(model.weight.item(), model.bias.item())   # ≈ 2, 1
```

### ⚠️ Lỗi hay gặp
- Quên cột 1 cho bias trong ma trận X.
- Sai dấu e (phải là e = ŷ − y). Gradient âm thì tham số **tăng**.
- Quên hệ số 2/N, hoặc quên ½ nếu đề cho loss có ½.

### ❓ Tự kiểm tra
1. Vì sao XᵀX có thể không khả nghịch? → Khi các cột của X phụ thuộc tuyến tính (đa cộng tuyến), hoặc khi số đặc trưng lớn hơn số mẫu.
2. Batch GD và SGD khác nhau thế nào? → Batch GD dùng gradient trung bình của N mẫu, cập nhật 1 lần mỗi epoch, quỹ đạo mượt. SGD dùng 1 mẫu mỗi lần, cập nhật N lần mỗi epoch, quỹ đạo nhiễu nhưng tốn ít bộ nhớ.
3. Nếu η quá lớn thì sao? → Dao động hoặc phân kỳ, loss tăng thay vì giảm.

---

## 06: Hồi quy logistic và đồ thị tính toán

### 🎯 Mục tiêu
Hiểu vì sao logistic regression dùng sigmoid và BCE; biết vẽ **đồ thị tính toán** và làm **lan truyền ngược** trên đồ thị.

### 💡 Hiểu bản chất
- **Phân lớp nhị phân** cần xác suất ŷ = P(y = 1 | x) nằm trong [0, 1]. Hàm **sigmoid σ(z) = 1/(1 + e⁻ᶻ)** "nén" mọi số thực về khoảng (0, 1).
- **Vì sao dùng BCE mà không dùng MSE:**
  - Giả định y tuân theo phân phối Bernoulli: p(y | x) = ŷʸ(1 − ŷ)¹⁻ʸ.
  - Cực đại log-likelihood ⇔ cực tiểu **Binary Cross-Entropy**. Điều này cũng tương đương với cực tiểu khoảng cách KL giữa phân phối dữ liệu và phân phối mô hình.
  - BCE phạt rất nặng khi mô hình **tự tin mà sai**: ŷ → 0 trong khi y = 1 thì L = −ln ŷ → ∞.
  - Đạo hàm theo z rất gọn: **ŷ − y**, không bị nhân thêm σ' nên không bị bão hòa gradient.
- **Đồ thị tính toán:** chia một phép tính phức tạp thành chuỗi phép tính nguyên tử.
  - **Forward:** đi xuôi để tính giá trị (lưu lại các kết quả trung gian).
  - **Backward:** đi ngược để tính gradient bằng **chain rule**, dùng lại các giá trị đã lưu (giống quy hoạch động).
  - Đây là cốt lõi của mọi framework deep learning (autograd).

### 📐 Công thức
- **BCE:** L = −y·ln ŷ − (1 − y)·ln(1 − ŷ). Khi y = 1 thì L = −ln ŷ; khi y = 0 thì L = −ln(1 − ŷ).
- **σ'(z) = σ(z)(1 − σ(z)).**
- **Gradient của logistic regression:** **∇w L = (ŷ − y)·x**. Không có nghiệm đóng, nên phải lặp gradient descent.
- **Ba loại nút trong đồ thị:** Input (x, y); Parameter (w, b); Compute (phép toán).
- **Quy tắc lan truyền ngược:**
  - grad(nút cha) += grad(nút con) × ∂(con)/∂(cha).
  - Bắt đầu với L.grad = 1.
  - **Nút rẽ nhánh (fan-out > 1): cộng dồn** gradient của mọi nhánh. Đây là chain rule nhiều biến: d/dy L(u(y), v(y)) = ∂L/∂u·u' + ∂L/∂v·v'.
- **Quy tắc nhanh cho từng loại cổng:**
  - Cổng **+** chia đều gradient cho mọi đầu vào.
  - Cổng **×** (a·b) đổi chéo: grad_a = upstream·b; grad_b = upstream·a.
  - Cổng **max** chỉ cho nhánh lớn nhất nhận gradient.

### ✏️ Ví dụ tính tay
**1. Logistic 1D** với x = 2, y = 1, w₀ = 0, w₁ = 0.5, η = 0.1.
- **Forward:**
  - u = w₀ + w₁x = **1**.
  - ŷ = σ(1) = **0.7311**.
  - L = −ln 0.7311 = **0.3133**.
- **Backward:**
  - ∂L/∂u = ŷ − y = **−0.2689**.
  - ∂L/∂w₀ = −0.2689.
  - ∂L/∂w₁ = −0.2689·x = **−0.5379**.
- **Cập nhật:** w₀ = 0 + 0.0269 = **0.0269**; w₁ = 0.5 + 0.0538 = **0.5538**. ŷ tăng, đúng hướng y = 1.

**2. Đồ thị nhỏ:** y = x², L = 2y, với x = 3.
- Forward: y = 9, L = 18.
- Backward: ∂L/∂y = 2; ∂L/∂x = 2·2x = **12**. Kiểm tra lại: L = 2x² nên L' = 4x = 12 ✓.

**3. Cổng cộng và nhân:** f = (x + y)·z với x = −2, y = 5, z = −4.
- q = 3, f = −12.
- ∂f/∂z = q = 3; ∂f/∂q = z = −4.
- ∂f/∂x = ∂f/∂y = −4.

### 🛠️ Áp dụng: vẽ đồ thị tính toán (dạng đề 3.2)
Các bước:
1. Viết mỗi dòng công thức thành một nút phép toán và một nút kết quả.
2. Tham số W, b là nút lá đi vào phép toán.
3. Ghi kích thước bên cạnh mỗi biến.

Với n = flatten(x), m = W⁽¹⁾n + b⁽¹⁾, h = ReLU(m), z = W⁽²⁾h + b⁽²⁾, y = softmax(z):

`x(10×10) →[flatten]→ n(100) →[×W⁽¹⁾(H×100)]→[+b⁽¹⁾]→ m(H) →[ReLU]→ h(H) →[×W⁽²⁾(10×H)]→[+b⁽²⁾]→ z(10) →[softmax]→ y(10)`

**Educational Framework (EDF)** là một framework mini ~150 dòng NumPy: mỗi nút có `.value` và `.grad`. `Forward()` duyệt các nút xuôi, `Backward()` duyệt ngược, `UpdateParameters()` thực hiện w −= η·grad. PyTorch làm đúng việc này với `loss.backward()`.

### ⚠️ Lỗi hay gặp
- Quên cộng dồn gradient ở nút rẽ nhánh.
- Nhầm ln với log₁₀ khi tính BCE. Trong deep learning luôn dùng **ln**.
- Dùng MSE cho bài toán phân lớp.

### ❓ Tự kiểm tra
1. Vì sao gradient của sigmoid + BCE theo z chỉ là ŷ − y? → Vì ∂L/∂ŷ = (ŷ − y)/(ŷ(1 − ŷ)), nhân với σ' = ŷ(1 − ŷ) thì triệt tiêu mẫu số.
2. Vì sao backprop hiệu quả? → Mỗi gradient cục bộ chỉ tính một lần và được dùng lại, giống quy hoạch động. Chi phí chỉ cỡ một lượt forward.

---

## 07: Perceptron và mạng nơ-ron

### 🎯 Mục tiêu
Hiểu perceptron như một **đường biên tuyến tính**; chuyển qua lại giữa đường biên và trọng số; dùng luật học perceptron; hiểu vì sao **XOR** cần mạng nhiều tầng; giải được dạng bài "mạng kích hoạt khi nào".

### 💡 Hiểu bản chất
- **Nơ-ron sinh học:** đuôi gai (dendrite) nhận tín hiệu → thân nơ-ron **cộng dồn** → so với **ngưỡng** → nếu vượt ngưỡng thì phát xung qua sợi trục (axon).
- **Perceptron** mô phỏng đúng hai bước đó:
  1. Cộng có trọng số: a = Σwᵢxᵢ + b.
  2. So ngưỡng bằng **hàm bước**: output = 1 (hoặc +1) nếu a ≥ 0, ngược lại 0 (hoặc −1).
- **Hình học:** a = 0 chính là một **đường thẳng** (trong 2D). Một perceptron chỉ chia mặt phẳng thành **hai nửa**, nên chỉ giải được bài toán **tách được tuyến tính** (AND, OR, NOT).
- **XOR không tách được tuyến tính:** các điểm (0,1), (1,0) thuộc lớp 1, còn (0,0), (1,1) thuộc lớp 0; không có đường thẳng nào tách được. Vì vậy cần **MLP**:
  - Tầng ẩn tạo vài đường thẳng (vài nửa mặt phẳng).
  - Tầng ra kết hợp chúng bằng AND / OR.
  - Nhiều nơ-ron hơn thì ghép được các miền phức tạp hơn, thậm chí xấp xỉ được hình tròn bằng nhiều đoạn thẳng.
- **Bias phải khác 0:** nếu không, đường biên bị buộc đi qua gốc tọa độ (0, 0), mất tính tổng quát.

### 📐 Công thức
- **Từ đường biên ra trọng số:** x₂ = ax₁ + c ⇔ ax₁ − x₂ + c = 0 → w = ±[a, −1], b = ±c. **Chọn dấu** bằng cách thử một điểm của lớp +1: điểm đó phải cho s ≥ 0.
- **Từ trọng số ra đường biên:** w₁x₁ + w₂x₂ + b = 0. Giao với trục x₁ tại −b/w₁, với trục x₂ tại −b/w₂.
- **Luật học perceptron:** **chỉ khi phân lớp sai** thì w ← w + η·t·x và b ← b + η·t (t ∈ {−1, +1}).
- **Hàm chi phí perceptron:** J(θ) = Σ_{x sai} (−t)(wᵀx + b) ≥ 0. J = 0 khi mọi mẫu đều đúng.
- **Các cổng logic** (hàm bước ra {0, 1}):
  - AND: x₁ + x₂ − 1.5.
  - OR: x₁ + x₂ − 0.5.
  - NOT: −x + 0.5.
  - **XOR** = step(OR − AND − 0.5).

### ✏️ Ví dụ tính tay
**1. Đề cũ 2.1:** đường biên x₂ = 2.5x₁ − 3, lớp +1 nằm phía trên.
- Viết lại: −2.5x₁ + x₂ + 3 = 0.
- Kiểm tra điểm (0, 0): s = 3 ≥ 0 → +1. Điểm này nằm phía trên đường thẳng, đúng với lớp +1.
- → **y = τ(−2.5x₁ + x₂ + 3)**.

**2. Luật học trên dữ liệu AND** (t: a, b, c = −1; d = +1), bắt đầu w = (0, 0), b = 0, η = 1.

| Mẫu | x | t | s | Dự đoán | Sai? | Cập nhật |
|---|---|---|---|---|---|---|
| a | (0,0) | −1 | 0 | +1 | ✗ | b = −1 |
| b | (0,1) | −1 | −1 | −1 | ✓ | — |
| c | (1,0) | −1 | −1 | −1 | ✓ | — |
| d | (1,1) | +1 | −1 | −1 | ✗ | w = (1,1), b = 0 |

Tiếp tục lặp, thuật toán **hội tụ sau 6 epoch** với **w = (2, 1), b = −3** (đường 2x₁ + x₂ = 3, tách được AND).

**3. Ví dụ trong DLCoBan 1.3.2 (mạng XOR):**
- n₁ = step(x₁ + x₂ − 1.5); n₂ = step(x₁ + x₂ − 0.5); o = step(−2n₁ + n₂ − 0.5).
- o = 1 ⇔ n₁ = 0 và n₂ = 1 ⇔ **0.5 ≤ x₁ + x₂ < 1.5**: dải giữa hai đường thẳng. Với x ∈ {0, 1} đây chính là **XOR**.

**4. Ví dụ "sinh viên xuất sắc":**
- Điều kiện 0.4·BTL + 0.6·CK ≥ 9 → w = [0.4, 0.6], bias −9.
- Thêm ràng buộc 0 ≤ điểm ≤ 10.

### 🛠️ Áp dụng: dạng "mạng kích hoạt khi nào"
1. Viết điều kiện kích hoạt của nơ-ron ra: o = 1 ⇔ Σ(w·o_ẩn) + b ≥ 0.
2. Liệt kê các tổ hợp {0, 1} của nơ-ron ẩn thỏa điều kiện.
3. Với mỗi nơ-ron ẩn, viết bất phương trình theo x₁, x₂.
4. Lấy giao các bất phương trình và vẽ miền (vùng tô đậm).

### ⚠️ Lỗi hay gặp
- Quên kiểm tra dấu bằng một điểm thử khi suy w từ đường thẳng.
- Nhầm hàm bước {0, 1} với {−1, +1}.
- Áp luật học cả khi mẫu đã đúng. Chỉ cập nhật khi **sai**.

### ❓ Tự kiểm tra
1. Vì sao một perceptron không giải được XOR? → XOR không tách được tuyến tính, mà perceptron chỉ vẽ được một đường thẳng.
2. Với w₀ = (−0.5, 1), b₀ = 0.5, có bao nhiêu điểm AND bị sai? → 3 điểm (a, b, c), J = 0.5 + 1.5 + 0 = 2.0 (đề cũ 2.2).
3. Luật học perceptron có luôn hội tụ không? → Có, **nếu dữ liệu tách được tuyến tính** (định lý hội tụ perceptron). Nếu không tách được thì lặp mãi.

---

## 08: MLP và mạng học sâu

### 🎯 Mục tiêu
Hiểu MLP và mạng sâu; chọn hàm kích hoạt có lý do; viết forward và backward dạng ma trận; tính được một bước huấn luyện bằng tay (M02).

### 💡 Hiểu bản chất
- **Logistic regression = mạng 1 nơ-ron** dùng sigmoid. **MLP** = xếp nhiều nơ-ron thành các **tầng**, nối **đầy đủ (fully-connected)** với nhau.
- **Mạng sâu** = MLP có nhiều tầng ẩn. Mỗi tầng có thể có số nơ-ron và hàm kích hoạt riêng, thường là ReLU ở tầng ẩn và sigmoid/softmax ở tầng ra.
- **Vì sao bắt buộc phải có hàm kích hoạt phi tuyến:** ghép nhiều phép affine thì vẫn ra một phép affine.
  W₂(W₁x + b₁) + b₂ = (W₂W₁)x + (W₂b₁ + b₂), nên nhiều tầng tuyến tính chỉ tương đương **một** tầng.
- **Vì sao dùng ma trận và GPU:** forward của cả batch chỉ là phép nhân ma trận, chạy song song rất nhanh trên GPU. Đây cũng là lý do mỗi tầng dùng chung một hàm kích hoạt.

### 📐 Hàm kích hoạt

| Hàm | Công thức | Đạo hàm | Ưu | Nhược |
|---|---|---|---|---|
| Sigmoid | 1/(1 + e⁻ˣ) | σ(1 − σ) ≤ 0.25 | ra (0,1), hiểu như xác suất | **triệt tiêu gradient** khi \|x\| lớn; **không zero-centered** nên gradient các trọng số cùng dấu, cập nhật zig-zag |
| tanh | (eˣ − e⁻ˣ)/(eˣ + e⁻ˣ) = 2σ(2x) − 1 | 1 − tanh² | zero-centered, ra (−1,1) | vẫn triệt tiêu gradient |
| ReLU | max(0, x) | 1 nếu x > 0, 0 nếu x ≤ 0 | không bão hòa phía dương, tính nhanh | **Dying ReLU**: nơ-ron có z ≤ 0 mãi thì không bao giờ học nữa |
| Leaky ReLU / PReLU | max(αx, x) | α khi x < 0 | khắc phục dying ReLU | thêm α (PReLU học α) |

### 📐 Forward và backward dạng ma trận
- **Forward:** z⁽ˡ⁾ = W⁽ˡ⁾a⁽ˡ⁻¹⁾ + b⁽ˡ⁾; a⁽ˡ⁾ = f(z⁽ˡ⁾). Bắt đầu với a⁽⁰⁾ = x.
- **Backward:**
  1. **δ⁽ᴸ⁾** = ∂L/∂z ở tầng ra. Bằng **ŷ − y** cho các cặp sigmoid + BCE, softmax + CE, identity + ½MSE.
  2. **∂L/∂W⁽ˡ⁾ = δ⁽ˡ⁾·a⁽ˡ⁻¹⁾ᵀ**; ∂L/∂b⁽ˡ⁾ = δ⁽ˡ⁾.
  3. **δ⁽ˡ⁻¹⁾ = (W⁽ˡ⁾ᵀδ⁽ˡ⁾) ⊙ f'(z⁽ˡ⁻¹⁾)**.
  4. W ← W − η·∂L/∂W. Dùng **W cũ** ở bước 3.
- **Cả batch m mẫu** (sách, Code 3.2):
  Z = WᵀX + b; A = σ(Z); dZ = A − Y; dW = (1/m)·X·dZᵀ; db = (1/m)·ΣdZ.
- **Đếm tham số:** tầng n_in → n_out có n_out·(n_in + 1) tham số.

### ✏️ Ví dụ tính tay (bài tập 3.6.1 trong DLCoBan, 1 nơ-ron sigmoid)
w₁ = w₂ = w_bias = 0.25; x₁ = 0.1, x₂ = 0.2; bias input = 1; y = 1; η = 0.1.
- **Forward:**
  - z = 0.025 + 0.05 + 0.25 = **0.325**.
  - ŷ = σ(0.325) = **0.5805**.
  - L = −ln 0.5805 = **0.5438**.
- **Backward:**
  - δ = ŷ − y = **−0.4195**.
  - ∂w₁ = δ·0.1 = −0.04195; ∂w₂ = δ·0.2 = −0.0839; ∂w_bias = δ·1 = −0.4195.
- **Cập nhật:** w₁ = **0.2542**; w₂ = **0.2584**; w_bias = **0.2919**.
- Ví dụ 2 tầng đầy đủ (M02): xem cheat sheet mục 11 (loss giảm 0.5 → 0.1922).

### 🛠️ Áp dụng (PyTorch)
```python
model = nn.Sequential(nn.Linear(3, 4), nn.ReLU(), nn.Linear(4, 3))  # 3→4→3: 31 tham số
loss_fn = nn.CrossEntropyLoss()          # đã gồm softmax → đưa vào logits, KHÔNG softmax trước
opt = torch.optim.Adam(model.parameters(), lr=1e-3)
for xb, yb in loader:
    loss = loss_fn(model(xb), yb); opt.zero_grad(); loss.backward(); opt.step()
```

**Chọn tầng ra:**
- Hồi quy → identity + MSE.
- Nhị phân → sigmoid + BCE (`BCEWithLogitsLoss`).
- K lớp → softmax + CE.

### ⚠️ Lỗi hay gặp
- Áp softmax rồi mới đưa vào `CrossEntropyLoss`, tức là softmax hai lần.
- Quên `zero_grad()` nên gradient bị cộng dồn qua các bước.
- Khởi tạo mọi trọng số bằng 0 ở MLP: các nơ-ron đối xứng, học giống hệt nhau.

### ❓ Tự kiểm tra
1. Vì sao sigmoid làm mạng sâu khó học? → σ' ≤ 0.25. Qua n tầng, gradient bị nhân với tích nhiều thừa số nhỏ hơn 0.25 nên co về 0 (vanishing).
2. Mạng 3 → 4 → 1 có bao nhiêu tham số? → 4·(3 + 1) + 1·(4 + 1) = **21**.
3. Nơ-ron ReLU có z < 0 thì gradient đi qua nó bằng bao nhiêu? → 0. Hàng trọng số tương ứng không được cập nhật ở mẫu đó.

---

## 09: Tối ưu hóa mạng học sâu (Regularization và Optimization)

### 🎯 Mục tiêu
Biết các kỹ thuật **chống overfitting** và các **thuật toán tối ưu** (SGD → Momentum → RMSprop → Adam); biết đọc đường cong học và gỡ lỗi khi huấn luyện.

### 💡 Hiểu bản chất
- **Regularization:** chấp nhận tăng bias một chút để **giảm variance**, kéo mô hình từ vùng "quá phức tạp" về vùng "vừa đủ".
- **Bề mặt loss của mạng sâu:**
  - **Không lồi:** có nhiều cực tiểu, nhưng phần lớn đều "tốt".
  - Có **vách dốc** (gradient bùng nổ), **điểm yên ngựa**, **vùng phẳng** (sigmoid bão hòa, dead ReLU), **thung lũng hẹp** (SGD đi zig-zag).
- **Momentum** giống viên bi lăn: mang theo "quán tính" từ các gradient trước, nên đi thẳng hướng đúng và giảm dao động.
- **RMSprop** chia gradient cho độ lớn trung bình gần đây của nó. Mỗi trọng số có bước học riêng: hướng dốc thì bước nhỏ, hướng thoải thì bước lớn.
- **Adam** = Momentum + RMSprop + hiệu chỉnh bias. Là lựa chọn mặc định.

### 📐 Regularization
- **Phạt tham số:** L̃ = L + αR(w). Chỉ áp cho trọng số, không áp cho bias.
  - **L2 (weight decay):** R = ½‖w‖² → **w ← (1 − ηα)w − η∇L**. Mỗi bước "co" trọng số lại. Tương đương MAP với prior Gauss.
  - **L1:** R = ‖w‖₁ → nghiệm **thưa** (nhiều w = 0), có tác dụng tự chọn đặc trưng.
- **Early stopping:** dừng khi lỗi validation bắt đầu tăng, lấy trọng số tốt nhất. Rẻ và phổ biến nhất.
- **Ensemble / Bagging:** lỗi bình phương kỳ vọng của trung bình K mô hình = **v/K + (K − 1)c/K**.
  - Lỗi các mô hình không tương quan (c = 0) thì lỗi giảm còn v/K.
  - Tương quan hoàn toàn (c = v) thì không lợi gì.
- **Dropout (μ ≈ 0.5):**
  - Khi train, tắt ngẫu nhiên nơ-ron; như huấn luyện một ensemble 2ᴹ mạng con dùng chung trọng số.
  - Chống "co-adaptation" (các nơ-ron dựa dẫm vào nhau).
  - Khi test, nhân trọng số với (1 − μ), hoặc dùng inverted dropout (chia 1/(1 − μ) ngay lúc train).
- **Data augmentation:** crop, lật, xoay, affine, blur, nhiễu, cutout, màu, thời tiết. **Phải giữ nguyên nhãn:** lật chữ "d" thành "b" hay xoay "6" thành "9" là sai.

### 📐 Optimization
- **Mini-batch SGD:** g = (1/B)·Σ∇L_b; w ← w − ηg.
  - **Iteration** = 1 lần cập nhật. **Epoch** = N/B iteration.
  - B càng lớn thì gradient càng ít nhiễu; chọn B lớn nhất mà bộ nhớ GPU cho phép.
- **Điều kiện hội tụ (Robbins–Monro):** Σηₜ = ∞ và Ση²ₜ < ∞, ví dụ ηₜ = η/t.
- **Momentum:** m ← β₁m + (1 − β₁)g; w ← w − ηm (β₁ = 0.9). **Nesterov:** tính g tại điểm "nhìn trước" w − ηβ₁m.
- **RMSprop:** v ← β₂v + (1 − β₂)g²; w ← w − η·g/(√v + ε) (β₂ = 0.999, ε = 10⁻⁸).
- **Adam:**
  - m ← β₁m + (1 − β₁)g; v ← β₂v + (1 − β₂)g².
  - m̂ = m/(1 − β₁ᵗ); v̂ = v/(1 − β₂ᵗ).
  - w ← w − η·m̂/(√v̂ + ε).
- **Lịch học:** η/t; mũ ηαᵗ; **step decay** (giảm một nửa sau mỗi K epoch).
- **Cải thiện dòng gradient:**
  - **Khởi tạo Xavier** (tanh/sigmoid) hoặc **He** (ReLU).
  - **BatchNorm:** x̂ = (x − μ_B)/√(σ²_B + ε); y = γx̂ + β.
  - **ResNet:** học phần dư, có skip connection.
  - **Gradient clipping** khi gradient bùng nổ.
- **Phương pháp bậc 2** (Newton, L-BFGS): không dùng trong deep learning vì Hessian quá lớn và không chính xác khi dùng mini-batch.

### ✏️ Ví dụ tính tay
- **L2:** w = 1, η = 0.1, α = 0.01, ∇L = 0.5 → w = (1 − 0.001)·1 − 0.05 = **0.949**.
- **Momentum** với g = 1 liên tục, β₁ = 0.9, m₀ = 0: m₁ = 0.1; m₂ = 0.19; m₃ = **0.271**. Momentum tăng dần (đây là lý do cần hiệu chỉnh bias).
- **Adam bước 1:** g = 0.5, η = 0.1.
  - m = 0.05, v = 0.00025.
  - m̂ = 0.5, v̂ = 0.25.
  - Bước = 0.1·0.5/0.5 = **0.1** = η·sign(g). Bước đầu của Adam luôn có độ lớn ≈ η.
- **L1 vs L2** (slide): x = (1, 2, 1); w₁ = (0, 0.75, 0) và w₂ = (0.25, 0.5, 0.25) cho cùng output.
  - ‖w₁‖₂² = 0.5625 > ‖w₂‖₂² = 0.375 → **L2 chọn w₂** (dàn đều trọng số).
  - ‖w₁‖₁ = 0.75 < ‖w₂‖₁ = 1 → **L1 chọn w₁** (thưa).

### 🛠️ Áp dụng: đọc đường cong học

| Hiện tượng | Chẩn đoán | Xử lý |
|---|---|---|
| Train loss và val loss đều cao, phẳng | Underfit | Tăng mô hình, train lâu hơn, giảm regularization |
| Cả hai vẫn đang giảm | Chưa hội tụ | Train thêm |
| Train loss giảm, val loss tăng | **Overfit** | Early stopping, dropout, L2, augmentation, thêm dữ liệu |
| Val loss dao động mạnh | Tập validation quá nhỏ | Tăng kích thước tập validation |
| Loss ra NaN | η quá lớn, log(0), chia cho 0 | Giảm η, thêm ε, clip gradient |

**Công thức gỡ lỗi:**
1. Overfit trên 1 mẫu, rồi 10 mẫu (accuracy phải ≈ 100%).
2. Tăng dần lên 100, 1.000, … mẫu.
3. Mỗi lần chỉ đổi **một** thứ.

```python
opt = torch.optim.Adam(model.parameters(), lr=1e-3, weight_decay=1e-4)   # Adam + L2
sched = torch.optim.lr_scheduler.StepLR(opt, step_size=10, gamma=0.5)    # step decay
nn.Dropout(0.5); nn.BatchNorm1d(64)
torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)                  # clipping
model.train() / model.eval()    # bật/tắt Dropout & BatchNorm đúng lúc
```

### ⚠️ Lỗi hay gặp
- Quên `model.eval()` khi đánh giá, nên dropout vẫn bật.
- Augmentation làm đổi nhãn.
- Quá nhiều kỹ thuật regularization cùng lúc dẫn tới underfit.
- Tính thống kê chuẩn hóa trên toàn bộ dữ liệu (rò rỉ dữ liệu).

### ❓ Tự kiểm tra
1. Vì sao dropout giống ensemble? → Mỗi mặt nạ (mask) ngẫu nhiên là một mạng con khác nhau. Khi test, ta dùng (xấp xỉ) trung bình của tất cả mạng con.
2. Adam khắc phục điều gì của SGD? → Một η chung cho mọi hướng khiến SGD hoặc quá chậm ở hướng thoải, hoặc dao động ở hướng dốc. Adam chuẩn hóa bước học theo từng trọng số và thêm quán tính.
3. Vì sao không dùng phương pháp Newton? → Ma trận Hessian có kích thước (số tham số)², không lưu và nghịch đảo nổi; ước lượng từ mini-batch thì quá nhiễu.

---

## 10: Mạng nơ-ron tích chập (CNN)

### 🎯 Mục tiêu
Hiểu phép tích chập, pooling, feature map, cơ chế **chia sẻ trọng số**; tính **kích thước output** và **số tham số**; tự tính conv và pool; mô tả LeNet-5 và CNN cho văn bản.

### 💡 Hiểu bản chất
- **Vì sao không dùng MLP cho ảnh:** ảnh 224×224×3 có 150.528 đầu vào. Một tầng FC 1000 nơ-ron đã cần khoảng 150 triệu trọng số; học chậm và dễ overfit.
- **Hai giả định của CNN:**
  1. **Cục bộ:** các pixel gần nhau liên quan với nhau, nên mỗi nơ-ron chỉ "nhìn" một vùng nhỏ (receptive field).
  2. **Chia sẻ trọng số:** một bộ lọc phát hiện cạnh dùng được ở **mọi vị trí** trong ảnh. Vì vậy cùng một bộ lọc trượt qua cả ảnh, rất ít tham số.
- **Bộ lọc là một "mẫu" cần tìm.** Phép tích chập đo mức "khớp" giữa vùng ảnh và mẫu: giá trị lớn nhất khi vùng ảnh khớp hoàn toàn với bộ lọc. Ghép kết quả của nhiều bộ lọc được **feature map**.
- **Đặc trưng theo tầng:** tầng đầu học cạnh và góc; tầng giữa học bộ phận; tầng sâu học vật thể (gợi ý từ Hubel & Wiesel → Neocognitron → LeCun).
- **Pooling:** giảm kích thước, giữ đặc trưng nổi bật, chịu được dịch chuyển nhỏ. Max pooling khử nhiễu tốt hơn average.
- **Tầng FC ở cuối là bắt buộc:** để ra quyết định (softmax / logistic) và có loss để lan truyền ngược, cập nhật luôn cả bộ lọc.

### 📐 Công thức
- **Kích thước output:** **O = ⌊(N + 2P − K)/S⌋ + 1** (N: cạnh vào, K: kernel, P: padding, S: stride).
  - "valid": P = 0.
  - "same" (S = 1): P = (K − 1)/2, khi đó O = N.
- **Độ sâu:**
  - Mỗi bộ lọc có độ sâu = **C_in** (số kênh đầu vào).
  - Output có độ sâu = **số bộ lọc**.
- **Số tham số Conv** = (K·K·C_in + 1)·C_out. **Không phụ thuộc kích thước ảnh.**
- **Pooling, ReLU, Flatten:** 0 tham số. Pool F×F (S = F): O = ⌊(N − F)/F⌋ + 1.
- **Dense** = (n_in + 1)·n_out. Flatten H×W×C → H·W·C.
- **Phép tích chập** (định nghĩa trong sách): S(i, j) = ΣₘΣₙ I(m, n)·K(i − m, j − n). Convolution thật lật kernel 180°; framework dùng cross-correlation (không lật). Kernel đối xứng thì như nhau.

### ✏️ Ví dụ tính tay
**1. Kích thước:**
- Ảnh 10×10, kernel 4×4, S = 1, P = 0 → O = 10 − 4 + 1 = **7**. Max pool 2×2 → **4×4** (biên bị lẻ thì lấy phần còn lại).
- 128×128×3, 32 bộ lọc 3×3, S = 2, P = 1 → O = ⌊127/2⌋ + 1 = **64** → **64×64×32**; tham số (27 + 1)·32 = **896**.

**2. Số tham số không phụ thuộc kích thước ảnh:** 10 bộ lọc 3×3×3 → (27 + 1)·10 = **280** tham số, ảnh to hay nhỏ đều vậy. So với FC: ảnh 10×10 nối đầy đủ tới 49 nơ-ron cần 4.900 trọng số, còn conv 4 bộ lọc 4×4 chỉ cần 64.

**3. Tích chập + max pool (đề cũ 4.2):** X 4×4, K là Laplacian 3×3 (tâm 1, bốn láng giềng −¼).
- Bản đồ 2×2 thu được: [[2.5, −1.5], [2.25, −0.75]].
- Max pool → **2.5**.

**4. LeNet-5:**

| Tầng | Output | Tham số |
|---|---|---|
| Input | 32×32×1 | 0 |
| Conv 5×5, 6 bộ lọc | 28×28×6 | (25 + 1)·6 = **156** |
| Pool 2×2 | 14×14×6 | 0 |
| Conv 5×5, 16 bộ lọc | 10×10×16 | (150 + 1)·16 = **2.416** |
| Pool 2×2 | 5×5×16 = 400 | 0 |
| FC 120 | 120 | 48.120 |
| FC 84 | 84 | 10.164 |
| Softmax 10 | 10 | 850 |
| **Tổng** | | **61.706** |

**5. Đề cũ 5.1** (28×28×1 → Conv 64 bộ lọc 3×3 → ReLU → MaxPool 2 → Flatten → Dense 128 → Dense 10): 640 + 0 + 0 + 0 + 1.384.576 + 1.290 = **1.386.506** tham số. Phần lớn tham số nằm ở tầng Dense đầu tiên.

### 🛠️ Áp dụng
**CNN cho ảnh (PyTorch):**
```python
model = nn.Sequential(
    nn.Conv2d(1, 64, 3), nn.ReLU(), nn.MaxPool2d(2),   # 28→26→13
    nn.Flatten(), nn.Linear(13*13*64, 128), nn.ReLU(), nn.Linear(128, 10))
sum(p.numel() for p in model.parameters())          # 1 386 506
```

**CNN cho văn bản (Kim, 2014):**
1. Câu có s từ, mỗi từ là vector d chiều → **ma trận câu s×d**.
2. Bộ lọc **h×d** (h = 2, 3, 4 tương ứng bi-, tri-, 4-gram) trượt **theo chiều dọc**.
3. Mỗi bộ lọc cho ra một vector → **1-max pooling** → một số.
4. Nối các số lại thành vector cố định → softmax.

Cấu hình trong bài báo: ReLU; h = 3, 4, 5 mỗi loại 100 bộ lọc; dropout 0.5; batch 50; word2vec 300 chiều (pre-trained từ Google News).

**Transfer learning:** lấy CNN đã huấn luyện trên ImageNet, giữ nguyên phần thân (backbone), thay và fine-tune các tầng cuối.

### ⚠️ Lỗi hay gặp
- Quên rằng bộ lọc có độ sâu bằng C_in khi đếm tham số.
- Quên +1 bias cho mỗi bộ lọc.
- Tính "same" padding sai khi S > 1.
- Đếm tham số cho tầng pooling (pooling không có tham số).

### ❓ Tự kiểm tra
1. Vì sao CNN cần ít tham số hơn MLP rất nhiều? → Nhờ kết nối cục bộ và chia sẻ trọng số: số tham số chỉ phụ thuộc kích thước bộ lọc và số kênh, không phụ thuộc kích thước ảnh.
2. Ảnh 32×32×3, conv 5×5, 10 bộ lọc, S = 1, P = 2 → output và tham số? → 32×32×10; tham số (75 + 1)·10 = 760.
3. Với câu có độ dài khác nhau, CNN văn bản xử lý thế nào? → Dùng 1-max pooling theo chiều thời gian, nên vector đầu ra luôn có độ dài cố định.

---

## 11: Mạng nơ-ron truy hồi (RNN)

### 🎯 Mục tiêu
Nhận diện dữ liệu chuỗi và dạng bài toán; viết công thức RNN; tính forward tay; hiểu BPTT, vanishing/exploding gradient; biết khi nào dùng LSTM / GRU / Bi-RNN.

### 💡 Hiểu bản chất
- **Dữ liệu chuỗi:** thứ tự mang ý nghĩa ("Tôi thích phở nhưng không thích bún bò" khác hẳn "Tôi thích bún bò nhưng không thích phở"). Độ dài thay đổi.
- **Vì sao MLP không hợp:**
  - Cần đầu vào độ dài cố định.
  - Nếu chỉ lấy k bước trước (mô hình tự hồi quy) thì không nhớ được quá k bước.
  - Quá nhiều tham số; không chia sẻ cách xử lý giữa các bước.
- **Ý tưởng RNN:** giữ một **trạng thái ẩn aₜ** như "bộ nhớ" tóm tắt mọi thứ đã đọc. Ở mỗi bước, trộn đầu vào mới với bộ nhớ cũ bằng **cùng một bộ trọng số**. Có thể hình dung như đọc sách: đọc từng từ và cập nhật hiểu biết trong đầu.
- **"Trải mạng" (unfold) theo thời gian:** RNN trở thành một mạng rất sâu có số tầng bằng độ dài chuỗi, các tầng dùng chung trọng số.
- **Vì sao RNN "quên":** gradient từ bước t truyền về bước k phải nhân qua (t − k) ma trận ∂aᵢ/∂aᵢ₋₁ = diag(1 − aᵢ²)·Wₐₐ.
  - Nếu các thừa số nhỏ hơn 1 thì gradient **triệt tiêu**, không học được phụ thuộc xa.
  - Nếu lớn hơn 1 thì gradient **bùng nổ** (khắc phục bằng clipping).

### 📐 Dạng bài toán

| Dạng | Ví dụ |
|---|---|
| one-to-many | sinh nhạc, sinh câu, chú thích ảnh |
| many-to-one | phân tích cảm xúc, phân loại spam |
| many-to-many đối xứng | gán nhãn từ loại, NER, thêm dấu tiếng Việt, dự báo theo từng ngày |
| many-to-many bất đối xứng (seq2seq) | dịch máy, nhận dạng giọng nói |

### 📐 Công thức

> **a₀ = 0; aₜ = f(Wₐₓ·xₜ + Wₐₐ·aₜ₋₁ + bₐ); ŷₜ = g(W_yₐ·aₜ + b_y)**

- f là tanh (hoặc ReLU); g là softmax (nhiều lớp) hoặc sigmoid (nhị phân).
- **Ký hiệu trong đề cũ:** sₜ = tanh(U·xₜ + W·sₜ₋₁), oₜ = softmax(V·sₜ).
- **Kích thước:** Wₐₓ (H×D), Wₐₐ (H×H), bₐ (H), W_yₐ (O×H), b_y (O).
  - Tổng tham số = HD + H² + H + OH + O, **không phụ thuộc độ dài chuỗi**.
- **Loss:**
  - Many-to-one: L = ℓ(ŷ_T, y_T).
  - Các dạng khác: L = gộp các ℓₜ (tổng hoặc trung bình).
- **BPTT:** ∂L/∂W = **Σ qua mọi bước t** (vì trọng số dùng chung). Có dạng đệ quy, ví dụ Pᵢ = f'(…)·(aᵢ₋₁ + Wₐₐ·Pᵢ₋₁).
- **LSTM:**
  - Các cổng: f, i, o = σ(·); ứng viên g = tanh(·).
  - **cₜ = f⊙cₜ₋₁ + i⊙g**; hₜ = o⊙tanh(cₜ).
  - Đường **cộng** qua cₜ giúp gradient truyền xa (∂cₜ/∂cₜ₋₁ = f).
  - Số tham số = 4·[H(D + H) + H].
- **GRU:** 2 cổng (z, r), không có cₜ; ít tham số hơn LSTM (3·[…]).
- **Bidirectional RNN:** chạy một RNN xuôi và một RNN ngược; hₜ = [h→ₜ; h←ₜ] (2H chiều). Dùng được ngữ cảnh "tương lai".

### ✏️ Ví dụ tính tay
**1. RNN vô hướng:** aₜ = tanh(0.5·xₜ + 1·aₜ₋₁), x = (1, 1).
- a₁ = tanh(0.5) = **0.4621**.
- a₂ = tanh(0.5 + 0.4621) = tanh(0.9621) = **0.7452**.
- Gradient truyền ngược một bước: ∂a₂/∂a₁ = 1·(1 − a₂²) = **0.4446** < 1. Qua nhiều bước, tích các số này co về 0, đó là **vanishing gradient**.

**2. Ví dụ trong sách (dự đoán chữ "HELLO"):**
- Bộ ký tự {H, E, L, O}, mã one-hot 4 chiều; trạng thái ẩn 3 chiều → Wₐₓ (3×4), Wₐₐ (3×3), W_yₐ (4×3).
- Đưa "H" rồi "E" vào → ŷ₂ = [0.23, 0.33, 0.18, 0.25] → mô hình đoán "E" thay vì "L". Nghĩa là chưa học, cần lan truyền ngược.
- Cập nhật: W_yₐ ← W_yₐ − η(ŷ − y)aᵀ.

**3. Đếm tham số:** D = 2, H = 3, O = 1 → 6 + 9 + 3 + 3 + 1 = **22**.

**4. Bài M04** (câu "i love sports"): xₜ là one-hot nên Wₐₓxₜ chính là **cột tương ứng** của Wₐₓ, không cần nhân. Tính h₁ → h₂ → h₃, rồi ŷ = σ(w·h₃ + b).

### 🛠️ Áp dụng (PyTorch, many-to-one)
```python
class SentimentRNN(nn.Module):
    def __init__(s, V, d=100, H=128):
        super().__init__(); s.emb = nn.Embedding(V, d)
        s.rnn = nn.LSTM(d, H, batch_first=True); s.fc = nn.Linear(H, 1)
    def forward(s, x):
        _, (h, _) = s.rnn(s.emb(x)); return s.fc(h[-1])   # chỉ dùng h_T
loss_fn = nn.BCEWithLogitsLoss()
```

### ⚠️ Lỗi hay gặp
- Quên h₀ = 0, hoặc quên cộng bias ở **mọi bước**.
- Dùng sai trạng thái hₜ₋₁ (phải là trạng thái mới nhất).
- Nghĩ rằng mỗi bước có trọng số riêng. **Không:** mọi bước dùng chung.
- Many-to-one mà tính loss ở mọi bước.

### ❓ Tự kiểm tra
1. Ưu điểm của RNN so với MLP? → Xử lý chuỗi độ dài bất kỳ; số tham số cố định; dùng được thông tin quá khứ; chia sẻ trọng số giúp tổng quát hóa tốt hơn.
2. Ba nhược điểm của RNN cơ bản và cách khắc phục? → Tính tuần tự nên khó song song (→ Transformer); quên phụ thuộc xa (→ LSTM/GRU); chỉ nhìn được quá khứ (→ Bi-RNN).
3. Dịch máy thuộc dạng nào? Còn dịch từng từ (word-by-word)? → Seq2seq (bất đối xứng). Dịch từng từ thì thành many-to-many đối xứng, nhưng sai ngữ pháp.

---

## 12: Xử lý ngôn ngữ tự nhiên bằng học sâu (NLP)

### 🎯 Mục tiêu
Nắm quy trình NLP (tiền xử lý → biểu diễn → mô hình); tính tay **Bag-of-Words** và **TF-IDF**; hiểu one-hot, auto-encoder và **word2vec (CBOW, Skip-gram)**; biết các kiến trúc học sâu cho văn bản.

### 💡 Hiểu bản chất
- **Máy chỉ hiểu số**, nên phải biến chữ thành vector. Cách biểu diễn tốt cần hai tính chất:
  1. Mỗi từ có đúng một biểu diễn.
  2. **Các từ cùng nghĩa thì vector gần nhau.**
- **One-hot:** vector |V| chiều, có một số 1. Đơn giản nhưng **thưa, số chiều rất lớn, và mọi cặp từ đều cách đều nhau** (cosine = 0), nên không mang nghĩa và dễ overfit khi từ điển lớn.
- **BoW / TF-IDF:** biểu diễn **cả văn bản** bằng cách đếm từ.
  - Đơn giản, tính nhanh, dễ so sánh hai văn bản.
  - **Mất thứ tự từ:** "lập trình tôi học hôm qua" và "hôm qua tôi học lập trình" có cùng vector.
- **Word embedding:** vector **đặc** d chiều (50–300) **học từ ngữ cảnh**, dựa trên giả thuyết "một từ được hiểu qua những từ đi cùng nó".
  - Vua − Nam + Nữ ≈ Nữ hoàng.
  - Auto-encoder nén one-hot N chiều xuống k chiều (Encoder N×k, Decoder k×N).
  - word2vec dùng ngữ cảnh để học: **CBOW** đoán từ giữa từ các từ xung quanh; **Skip-gram** đoán các từ xung quanh từ từ giữa.

### 📐 Quy trình NLP cổ điển
1. **Tiền xử lý:**
   - Xử lý chuỗi thô (bỏ ký tự lạ, viết thường).
   - **Tách từ (tokenization)**: tiếng Việt cần nối từ ghép như "hôm_qua", "lập_trình".
   - Stemming / lemmatization ("ate" → "eat").
   - Gán nhãn từ loại (POS).
   - **Bỏ stop word** ("và", "nhưng", "thì", "là"…).
2. **Mô hình hóa:** rút trích đặc trưng (BoW, TF-IDF, embedding) → mô hình học máy / học sâu.

### 📐 Công thức
- **TF(t, d)** = f(t, d) / max_u f(u, d) (chuẩn hóa theo từ xuất hiện nhiều nhất trong d).
- **IDF(t, D)** = log(|D| / |{d ∈ D : t ∈ d}|). Từ xuất hiện ở **mọi** văn bản có IDF = log 1 = 0, tức không quan trọng. Để tránh chia cho 0, cộng 1 vào mẫu số.
- **TF-IDF** = TF × IDF.
- **Lớp Embedding:** E ∈ ℝ^{|V|×d}; e(w) = one-hot(w)ᵀ·E, tức lấy **hàng** tương ứng của E. Số tham số = |V|·d.
- **CBOW:** h = trung bình embedding các từ ngữ cảnh → điểm uⱼ = W'ⱼᵀh → softmax → tối đa hóa P(từ mục tiêu | ngữ cảnh).
- **Độ tương đồng giữa hai từ:** cosine giữa hai vector.

### ✏️ Ví dụ tính tay (Ví dụ 4.2.1–4.2.2 trong sách)
Ba văn bản đã tách từ:
- D1 = "Hôm_qua tôi học lập_trình"
- D2 = "Hôm_nay tôi cũng học lập_trình"
- D3 = "Ngày_mai tôi không học lập_trình"

Từ vựng (8 từ): [hôm_qua, hôm_nay, ngày_mai, tôi, cũng, không, học, lập_trình].

**BoW:**
- D1 → [1, 0, 0, 1, 0, 0, 1, 1]
- D2 → [0, 1, 0, 1, 1, 0, 1, 1]
- D3 → [0, 0, 1, 1, 0, 1, 1, 1]

**TF-IDF** (log cơ số 10, TF = 1 vì mỗi từ xuất hiện một lần):
- "tôi", "học", "lập_trình" có mặt ở cả 3 văn bản → IDF = log(3/3) = **0**, nên bị loại.
- "hôm_qua" chỉ ở 1 văn bản → IDF = log(3/1) = **0.477**.
- Kết quả:
  - D1 → [0.48, 0, 0, 0, 0, 0, 0, 0]
  - D2 → [0, 0.48, 0, 0, 0.48, 0, 0, 0]
  - D3 → [0, 0, 0.48, 0, 0, 0.48, 0, 0]
- → TF-IDF chỉ giữ lại những từ **phân biệt** được các văn bản.

### 🛠️ Áp dụng: các kiến trúc cho phân loại văn bản

| Kiến trúc | Ý tưởng | Ưu / nhược |
|---|---|---|
| TF-IDF + mô hình cổ điển (SVM, NB, LR) | đếm từ có trọng số | nhanh, baseline tốt; mất thứ tự |
| MLP trên **trung bình embedding** (M04) | x = (1/T)·Σe(wₜ) | đơn giản; mất thứ tự ("dog bites man" = "man bites dog") |
| **CNN văn bản** (Kim, 2014) | bộ lọc n-gram + 1-max pool | nhanh, bắt cụm từ cục bộ |
| **RNN / LSTM** | đọc tuần tự, giữ ngữ cảnh | nắm được thứ tự; chậm |

**Kiến trúc học sâu cho NLP** gồm 3 phần: tiền xử lý → **tầng nhúng (Embedding)** → mạng học sâu (CNN/RNN) → tầng ra.

```python
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
X = TfidfVectorizer().fit_transform(docs)      # ma trận văn bản × từ
```

### ⚠️ Lỗi hay gặp
- Không tách từ ghép tiếng Việt, khiến "học" và "học_sinh" bị coi như nhau.
- Fit vectorizer trên cả tập test (rò rỉ dữ liệu).
- Quên rằng TF-IDF và BoW làm mất thứ tự từ.

### ❓ Tự kiểm tra
1. Vì sao one-hot không biểu diễn được nghĩa? → Mọi cặp vector one-hot đều vuông góc, nên khoảng cách giữa "mèo – chó" bằng "mèo – xe".
2. CBOW và Skip-gram khác nhau thế nào? → CBOW dùng ngữ cảnh để đoán từ giữa (nhanh, tốt với từ phổ biến). Skip-gram dùng từ giữa để đoán ngữ cảnh (tốt với từ hiếm).
3. Từ "là" xuất hiện trong mọi văn bản thì TF-IDF bằng bao nhiêu? → 0, vì IDF = log 1 = 0.

---

## 13: Mô hình ngôn ngữ (Language Model)

### 🎯 Mục tiêu
Hiểu mô hình ngôn ngữ là gì; tính xác suất câu bằng **n-gram**; đánh giá bằng **perplexity**; biết huấn luyện RNN-LM và **sinh văn bản**; biết dùng mô hình ngôn ngữ để **sửa lỗi**.

### 💡 Hiểu bản chất
- **Mô hình ngôn ngữ** trả lời câu hỏi "câu này có tự nhiên không?" và "từ tiếp theo là gì?". Hai câu hỏi này **tương đương** nhờ chain rule.
- **Ứng dụng:**
  - Dịch máy: P("high winds tonight") > P("large winds tonight").
  - Sửa chính tả: "minuets" → "minutes".
  - Nhận dạng giọng nói: "pear salad" và "pair salad" đọc giống nhau, mô hình ngôn ngữ chọn câu hợp lý hơn.
  - Gợi ý bàn phím; sinh văn bản (GPT-2).
- **Vì sao cần giả định Markov:** câu có vô số dạng, không thể đếm đủ cả câu. Ta giả định từ tiếp theo **chỉ phụ thuộc k từ gần nhất**.
- **Chọn n là đánh đổi bias – variance:**
  - n nhỏ thì không bắt được phụ thuộc xa ("The **man** who moves mountain **begins**…": "begins" phụ thuộc "man", cách 4 từ).
  - n lớn thì dữ liệu thưa (|V|ⁿ tổ hợp), cần **smoothing** (ví dụ Laplace: +1).
- **RNN-LM** không bị giới hạn bởi n cố định: trạng thái ẩn mang theo toàn bộ lịch sử (về lý thuyết).

### 📐 Công thức
- **Chain rule:** **P(w₁…wₙ) = Πᵢ P(wᵢ | w₁…wᵢ₋₁)**.
- **Markov bậc k:** P(wᵢ | w₁…wᵢ₋₁) ≈ P(wᵢ | wᵢ₋ₖ…wᵢ₋₁).
- **Bigram (ước lượng hợp lý cực đại):** **P(wᵢ | wᵢ₋₁) = count(wᵢ₋₁, wᵢ)/count(wᵢ₋₁)**.
  - Trigram: count(wᵢ₋₂, wᵢ₋₁, wᵢ)/count(wᵢ₋₂, wᵢ₋₁).
  - Laplace smoothing: (count + 1)/(count + |V|).
- **Perplexity:** PP = 2^{H} = (Π pₜ)^(−1/T) = exp(trung bình −ln pₜ). **Càng nhỏ càng tốt.** Có thể hiểu là "mô hình phân vân trung bình giữa PP lựa chọn".
- **RNN-LM:**
  - x⁽¹⁾ = 0 (hoặc `<SOS>`), a⁽⁰⁾ = 0, x⁽ᵗ⁺¹⁾ = y⁽ᵗ⁾ (từ đúng, gọi là teacher forcing).
  - ŷ⁽ᵗ⁾ = softmax(W_y·a⁽ᵗ⁾) là phân phối của từ tiếp theo.
  - Loss: **L = Σₜ −Σᵢ yᵢ⁽ᵗ⁾·log ŷᵢ⁽ᵗ⁾** (cross-entropy từng bước).
  - Ví dụ: |V| = 8, H = 5 → Wₐₐ 5×5, Wₐₓ 8×5, W_y 5×8.
- **Khoảng cách Levenshtein:** số phép **thêm / xóa / thay** ít nhất để biến chuỗi a thành chuỗi b (quy hoạch động).

### ✏️ Ví dụ tính tay
**1. Bigram** trên 3 câu:
- `<s> I am Sam </s>`
- `<s> Sam I am </s>`
- `<s> I do not like green eggs and ham </s>`

Các xác suất:
- P(I | <s>) = 2/3; P(Sam | <s>) = 1/3.
- P(am | I) = 2/3; P(do | I) = 1/3.
- P(Sam | am) = 1/2; P(</s> | am) = 1/2.
- P(</s> | Sam) = 1/2; P(I | Sam) = 1/2.

→ P(`<s> I am Sam </s>`) = 2/3 · 2/3 · 1/2 · 1/2 = **1/9 ≈ 0.111**.

**2. Perplexity:** mô hình gán xác suất 0.5 và 0.25 cho hai từ → PP = (0.5·0.25)^(−1/2) = √8 = **2.83**.

**3. Levenshtein:** "kitten" → "sitting" = **3** (thay k → s, thay e → i, thêm g).

**4. Sửa lỗi bằng ngưỡng** (ví dụ trong sách):
- P("The apple and") = 3·10⁻⁵ → ngưỡng = 1% = 3·10⁻⁷.
- P("…and pair") = 5·10⁻⁸ thấp hơn ngưỡng → **nghi ngờ "pair" sai**.
- Ứng viên thay thế: "pear" (2.5·10⁻⁶), "strawberry" (4·10⁻⁶).
- Chọn theo **lĩnh vực**:
  - Speech-to-text: chọn từ phát âm gần nhất ("pear" và "pair" đều đọc là pe-a, khoảng cách 0).
  - OCR: chọn ký tự có nét giống (1/l/I, 9/g/q).
  - Lỗi gõ phím: Edit model (replace / transpose / delete / insert) và chọn ứng viên có xác suất cao nhất.

### 🛠️ Áp dụng: sinh văn bản
- **Greedy:** luôn chọn argmax. Dễ lặp lại nhàm chán.
- **Beam search:** giữ k nhánh tốt nhất.
- **Random sampling:** lấy mẫu theo phân phối.
  - Dùng hàm phân phối tích lũy (CDF) và số ngẫu nhiên đều r ~ U[0, 1]: chọn từ đầu tiên có CDF ≥ r.
  - Ví dụ P = [0.2, 0.01, 0.02, 0.1, …] → CDF = [0.2, 0.21, 0.23, 0.33, …]; r = 0.3 → chọn từ thứ 4.
  - Trong code: `np.random.choice(V, p=probs)`.
- **Gợi ý đầu câu:** đưa trước k từ gợi ý (ví dụ "Thúy Kiều"), bỏ qua đầu ra của chúng, rồi để mô hình sinh tiếp.
- **Mức từ vs mức ký tự:**
  - Mức ký tự: từ vựng nhỏ, không sinh ra `<UNK>`, ít tiền xử lý; nhưng huấn luyện lâu hơn.
  - Mức từ: phổ biến hơn trong thực tế.
- **Tiền xử lý:** số → `<NUM>`, từ hiếm → `<UNK>`, thêm `<SOS>` / `<EOS>`.

### ⚠️ Lỗi hay gặp
- Quên token `<s>` / `</s>` khi đếm bigram.
- Nhầm perplexity càng lớn càng tốt (ngược lại: càng nhỏ càng tốt).
- Tính xác suất câu dài trực tiếp thì bị tràn số dưới (underflow) → cộng log thay vì nhân.

### ❓ Tự kiểm tra
1. Vì sao chỉ xét cụm ngắn "and pair" thì không phát hiện được lỗi? → Cụm ngắn quá phổ biến nên xác suất vẫn cao (1.3·10⁻⁴, còn lớn hơn "and pear"). Cần đủ ngữ cảnh phía trước mới thấy xác suất tụt.
2. Ưu điểm của RNN-LM so với n-gram? → Không bị giới hạn ngữ cảnh n từ; tổng quát hóa nhờ embedding (từ tương tự thì dự đoán tương tự); không cần lưu bảng đếm khổng lồ.
3. Đánh giá extrinsic và intrinsic khác nhau thế nào? → Extrinsic: đặt mô hình vào tác vụ thật (sửa chính tả, dịch) rồi đo kết quả; chính xác nhưng tốn công. Intrinsic: đo perplexity trên tập test; nhanh.

---

## 14–15: Thiết kế mạng nơ-ron (ôn tập cuối khóa)

### 🎯 Mục tiêu
Từ một mô tả bài toán, **thiết kế được kiến trúc hoàn chỉnh**: đầu vào, các tầng, hàm kích hoạt, tầng ra, loss, và lý do cho từng lựa chọn (dạng M05, Exercise_Design-NN).

### 🛠️ Quy trình thiết kế (5 câu hỏi)
1. **Dữ liệu là gì?**
   - Bảng số → MLP.
   - Ảnh → CNN.
   - Chuỗi hoặc văn bản → RNN / LSTM (hoặc CNN văn bản).
   - Văn bản ra văn bản → Seq2Seq.
2. **Đầu ra là gì?**

   | Bài toán | Tầng ra | Loss |
   |---|---|---|
   | Hồi quy (số thực, có thể âm) | 1 nơ-ron **identity** | MSE (MAE / Huber nếu có ngoại lai) |
   | Nhị phân | 1 nơ-ron **sigmoid** | BCE |
   | K lớp loại trừ nhau | K nơ-ron **softmax** | Cross-entropy |
   | Đa nhãn | K nơ-ron **sigmoid** độc lập | Tổng K BCE |
   | Đa nhiệm (multi-task) | nhiều đầu ra, mỗi đầu loss riêng | L = L₁ + λL₂ |

3. **Tầng ẩn:** ReLU (mặc định); tanh trong RNN; số tầng và số nơ-ron là **siêu tham số** cần tinh chỉnh trên tập validation.
4. **Chống overfitting:** dropout, L2, early stopping, augmentation.
5. **Huấn luyện:** Adam, mini-batch, lịch học; chia train / val / test (dữ liệu thời gian thì **chia theo thời gian**, không xáo trộn).

### 💡 Các lập luận "vì sao" thường bị hỏi
- **Không dùng sigmoid / ReLU cho đầu ra hồi quy:** sigmoid ép giá trị về (0, 1), ReLU cắt mất giá trị âm.
- **Không dùng MSE cho phân lớp:** MSE + sigmoid bị nhân thêm σ', dễ bão hòa và học chậm. BCE cho gradient ŷ − y gọn.
- **RNN hơn trung bình embedding:** RNN giữ thứ tự và ngữ cảnh.
- **LSTM hơn RNN:** đường cộng qua trạng thái ô cₜ và cổng quên giúp nhớ xa.
- **Seq2Seq bị nút thắt** (cả câu nguồn nén vào một vector) → dùng **attention**.
- **Phát hiện bất thường theo phần dư:** chỉ cảnh báo được **sau khi** đo được giá trị thật yₜ.

---

## Phụ lục: Bài tập lớn (15%)
| Mã | Đề tài | Kiến thức dùng |
|---|---|---|
| BTL01 | Function Approximation | MLP hồi quy (chương 08–09) |
| BTL02 | Emotion Recognition | CNN phân lớp ảnh (chương 10) |
| BTL03 | Chuyển code Keras → PyTorch | Framework, vòng lặp huấn luyện (chương 05, 08) |

---

*Nguồn: Google Classroom lớp Học sâu DCT123C3 (đề cương, slide DL01–DL13, sách DLCoBan chương 1–7), đọc ngày 05/12/2026. Các con số trong ví dụ đã được kiểm tra lại bằng Python.*
*Xem thêm: [on-tap-giua-ky-cuoi-ky.md](on-tap-giua-ky-cuoi-ky.md) · [cheatsheet 4 tờ](cheatsheet/cheatsheet_M01-M05.pdf)*
