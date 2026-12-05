# Nội dung cốt lõi các chương: Học sâu (841457), lớp DCT123C3

> Tổng hợp từ Google Classroom của lớp **SGU26K2_HocSau_S2_DCT123C3_S2_0709**: đề cương môn học, các slide và chương sách "DLCoBan" mà giảng viên đăng theo từng chủ đề 01–15.
> Mỗi chương gồm: tài liệu trên lớp → ý cốt lõi → công thức / dạng bài cần nắm.

---

## 0. Thông tin môn học và cách tính điểm

**Đề cương (Học sâu 2020–2024)**
- 4 tín chỉ: 45 tiết lý thuyết, 30 tiết thực hành.
- Tài liệu bắt buộc: Géron, *Hands-On ML with Scikit-Learn, Keras & TensorFlow*.
- Tài liệu tham khảo: Haykin, *Neural Networks and Learning Machines*; Kelleher, *Deep Learning*.

**Cách tính điểm**

| Thành phần | Trọng số | Nội dung |
|---|---|---|
| Chuyên cần, thái độ | 10% | — |
| Bài tập + kiểm tra giữa kỳ | 40% | Trên Classroom chia thành: **"THI GIỮA KỲ (15%)" = M01–M05** và **"BÀI TẬP LỚN (15%)" = BTL01–BTL03** |
| Thi cuối kỳ | 50% | **Tự luận, được dùng tài liệu** |

> ⚠️ **Lưu ý:** trên Classroom, phần "giữa kỳ" chính là 5 bài M01–M05 (đã nộp). Kỳ thi cần ôn tiếp theo là **cuối kỳ**: tự luận, mở tài liệu, phủ toàn môn.

**Đề cương chia 6 chương; Classroom dạy theo 15 chủ đề:**

| Chương (đề cương) | Chủ đề trên Classroom |
|---|---|
| 1. Giới thiệu học sâu | 01 Tổng quan · 02 Quy trình ML/DL · 03 EDA & tiền xử lý · 04 Huấn luyện & tinh chỉnh |
| 2. Mạng nơ-ron nhân tạo | 05 Hồi quy & phân lớp · 06 Hồi quy logistic & đồ thị tính toán · 07 Perceptron · 08 MLP |
| 3–4. Huấn luyện & tinh chỉnh mạng sâu | 09 Tối ưu hóa (Regularization, Optimization) |
| 5. CNN | 10 Mạng CNN |
| 6. RNN | 11 Mạng RNN · 12 NLP · 13 Mô hình ngôn ngữ |
| Ôn tập | 14 Chủ đề nâng cao (Applied Exercise Regression) · 15 Ôn tập (Exercise Design-NN) |

---

## 01: Tổng quan về học sâu (07/09)
**Tài liệu:** DL01 – ML Introduction · Tổng quan về học sâu · Tổng quan về trí tuệ nhân tạo · Bài EX-LT01 (đọc paper, Nobel Vật lý 2024)

**Cốt lõi**
- **Định nghĩa của Tom Mitchell:** một chương trình "học" khi hiệu năng **P** trên tác vụ **T** tăng nhờ kinh nghiệm **E**. Ví dụ: lọc spam có T = phân loại email, P = % phân loại đúng, E = email đã gán nhãn.
- **Lập trình truyền thống vs ML:** truyền thống là Data + Program → Output; ML là Data + Output → Program.
- **Khi nào dùng ML:** không có chuyên gia; chuyên gia không giải thích được (nhận dạng giọng nói); cần cá nhân hóa; dữ liệu khổng lồ.
- **4 loại học:** có giám sát (hồi quy / phân lớp), không giám sát (phân cụm, giảm chiều), bán giám sát, tăng cường (agent – state – action – reward).
- **Mọi thuật toán ML = Representation + Optimization + Evaluation.**
- **Giả định i.i.d.:** train và test cùng phân phối. Nếu khác phân phối thì cần transfer learning.
- **Lịch sử:** Perceptron (1950s–60s) → Minsky & Papert chỉ ra perceptron không học được XOR → backprop (1980s) → SVM, ensemble (1990s–2000s) → Deep learning (2010s).

---

## 02: Quy trình máy học / học sâu (14/09)
**Tài liệu:** DL02 – Kaggle competition · **DL02b – Modeling** · DL02c – Modeling với Scikit-Learn · Thực hành Titanic, dự đoán giá nhà · Lab02 (PyTorch)

**Cốt lõi**
- **Học có giám sát là xấp xỉ hàm:** tồn tại hàm thật y = f(x) chưa biết. Ta tìm giả thuyết h trong không gian giả thuyết H sao cho ŷ = h(x) ≈ y.
- **Hàm loss:**
  - Hồi quy: L1 = |y − ŷ|, L2 = (y − ŷ)².
  - Phân lớp: 0/1 loss, cross-entropy.
- **Empirical loss** = trung bình loss trên tập dữ liệu. Ta chọn h* = argmin empirical loss.
- **Consistency vs Simplicity:**
  - Mô hình quá phức tạp thì **overfitting**.
  - Muốn mô hình đơn giản: giới hạn H (model bias), chọn bớt đặc trưng, hoặc **regularization**: h* = argmin [Loss + λ·Complexity(h)].
- **Bias – Variance:** high bias thì quá đơn giản; high variance thì nhạy với dữ liệu. Đây là một sự đánh đổi.
- **Quy trình huấn luyện chuẩn:**
  1. Giữ lại **test set** (~20%) để ước lượng lỗi tổng quát.
  2. Tách **validation set** (~20%) từ phần train.
  3. Huấn luyện nhiều mô hình với các siêu tham số khác nhau (grid search).
  4. Chọn mô hình tốt nhất trên validation.
  5. Huấn luyện lại trên train + validation.
  6. Đánh giá **một lần** trên test.
- **Baseline:**
  - Weak baseline: luôn đoán lớp phổ biến nhất (dễ có accuracy cao giả tạo khi dữ liệu mất cân bằng lớp).
  - Strong baseline: so với kết quả đã công bố.
- **Learning curve:** càng nhiều dữ liệu thì accuracy càng tăng, rồi bão hòa. Không vượt được Bayes error.
- **Các họ mô hình có giám sát:**
  - Hồi quy tuyến tính: nghiệm giải tích w* = (XᵀX)⁻¹Xᵀy, hoặc dùng gradient descent.
  - Naive Bayes.
  - Cây quyết định.
  - kNN.
  - (Cả ba mô hình sau đều xấp xỉ bộ phân lớp Bayes.)
- **Feature engineering:** thêm đặc trưng dẫn xuất (x₁x₂, x², ln x), embedding, chọn đặc trưng. Mạng sâu tự học đặc trưng (end-to-end).
- **CRISP-DM (6 bước):**
  1. Business Understanding
  2. Data Understanding
  3. Data Preparation
  4. Modeling
  5. Evaluation
  6. Deployment

  Có hai cặp bước lặp lại qua lại: 1 ↔ 2 và 3 ↔ 4. Đề cũ câu 1.1 hỏi phần này.

---

## 03: EDA & Data Preprocessing
**Tài liệu:** **DL03a – Data Exploration** · DL03b – Feature Manipulation · DL03c – Feature Engineering & Missing Values · [TH3] · Lab03 (House Prices)

**Cốt lõi**
- **Thang đo thuộc tính:**

  | Thang | Phép toán hợp lệ | Ví dụ |
  |---|---|---|
  | Nominal | = ≠ | mã số, màu mắt |
  | Ordinal | + < > | xếp hạng, điểm chữ |
  | Interval | + + − | °C, ngày tháng |
  | Ratio | + × ÷ | Kelvin, tuổi, độ dài |

  Ngoài ra phân biệt thuộc tính **rời rạc** và **liên tục**.
- **Các kiểu tập dữ liệu:**
  - Record (data matrix, document term-vector, transaction).
  - Graph.
  - Ordered (chuỗi, chuỗi thời gian, không gian – thời gian).
- **Chất lượng dữ liệu:**
  - Các vấn đề: nhiễu, ngoại lai (outlier), giá trị thiếu, trùng lặp.
  - Cách xử lý thiếu: xóa dòng, xóa cột, bỏ qua, hoặc **điền khuyết (imputation)** bằng mean/median/kNN.
- **Tiền xử lý:**
  - Aggregation; sampling (có / không hoàn lại, phân tầng).
  - **Curse of dimensionality** → giảm chiều bằng PCA, SVD, ISOMAP, t-SNE, autoencoder.
  - Chọn đặc trưng: embedded / filter / wrapper / brute-force.
  - Tạo đặc trưng; rời rạc hóa và nhị phân hóa.
  - **Chuẩn hóa z-score:** x' = (x − x̄)/s.
- **Độ đo khoảng cách và tương đồng:**
  - Euclid (L2), Manhattan (L1), Chebyshev (L∞) đều là trường hợp riêng của Minkowski.
  - Cosine = A·B / (‖A‖‖B‖).
  - Với vector nhị phân: SMC và Jaccard (Jaccard bỏ qua các cặp 0-0).
  - Phải chuẩn hóa trước khi tính khoảng cách nếu các thuộc tính khác thang đo.
- **EDA:**
  - Thống kê tóm tắt: mean, median (bền với ngoại lai), mode, range, variance, IQR, percentile, tương quan Pearson.
  - Trực quan hóa: histogram, boxplot, scatter, pair plot.

---

## 04: Model Training & Finetuning
**Tài liệu:** **DL04a – Model Selection** · DL04bc – Models Algorithms 01+02 · [Review] Modeling · [TH04] mẫu dự án ML/DL (Keras, PyTorch) · BT03

**Cốt lõi**
- **Underfitting:** lỗi train và lỗi test đều cao. **Overfitting:** lỗi train thấp nhưng lỗi tổng quát cao.
- **Nguyên nhân overfitting:** nhiễu trong dữ liệu, quá ít mẫu, mô hình quá phức tạp.
- **Occam's Razor:** hai mô hình có lỗi tương đương thì chọn mô hình đơn giản hơn.
- **Ma trận nhầm lẫn và các chỉ số:**
  - Accuracy = (TP + TN)/N. Dễ đánh lừa khi **dữ liệu mất cân bằng lớp**: ví dụ 99.9% accuracy mà không bắt được mẫu dương nào.
  - Precision = TP/(TP + FP).
  - Recall = TP/(TP + FN).
  - F1 = 2PR/(P + R).
  - Cost matrix (chi phí cho từng loại sai). Kappa (so với đoán ngẫu nhiên).
- **ROC / AUC:**
  - Trục tung TPR, trục hoành FPR, vẽ khi đổi ngưỡng.
  - Điểm (1,0) là lý tưởng. Đường chéo tương ứng đoán ngẫu nhiên.
  - AUC = 1 là hoàn hảo; AUC = 0.5 là ngẫu nhiên.
- **Ước lượng lỗi tổng quát:**
  - Holdout (80/20); **k-fold cross-validation** (lấy trung bình k lần).
  - Khi tinh chỉnh siêu tham số: train / **validation** / test.
- **Khoảng tin cậy của accuracy:** acc ± z·√(acc(1 − acc)/n), với z = 1.96 ở mức 95%. Ví dụ: acc = 0.8, n = 100 → [0.722; 0.878].
- **So sánh hai mô hình:** dùng kiểm định thống kê trên hiệu accuracy.

---

## 05: Hồi quy tuyến tính và phân lớp
**Tài liệu:** **DL05 – Linear Regression & Logistic** · DL05 – PyTorch Intro · DL05 – Keras Intro · Regression_Demo · BT04 · M01

**Cốt lõi**
- **Ôn đại số tuyến tính:** vector, tích vô hướng a·b = ‖a‖‖b‖cos θ, ma trận nghịch đảo, giải hệ Ax = b.
- **Đường quyết định** w·x = b:
  - w·x > b → lớp 1; w·x < b → lớp 2.
  - w là vector pháp tuyến, b là bias.
- **Hồi quy tuyến tính:** y = ax + b.
  - Tìm a, b bằng cách tối thiểu tổng bình phương sai số R(a, b) = Σ(ŷᵢ − yᵢ)².
  - Cho ∂R/∂a = 0 và ∂R/∂b = 0 để được hệ phương trình. Ví dụ slide: 5 người, chiều cao → cân nặng.
- **Nghiệm bình phương tối thiểu (pseudo-inverse):** x = (AᵀA)⁻¹Aᵀb. Rất tốn kém khi số chiều lớn → dùng **gradient descent**.
- **Hệ số tương quan** r đo mức tương quan tuyến tính: dương, âm, hoặc không tương quan.
- **Cập nhật bằng gradient descent:** w ← w − η ∂C/∂w, với C = ½Σ(tᵢ − yᵢ)².
- **Dạng bài:** Batch GD tính tay (M01), SGD (M03 phần A).

---

## 06: Hồi quy logistic và đồ thị tính toán
**Tài liệu:** **DL06a – Computation graphs** · DL06b – [Revisited] Hồi quy tuyến tính · DLCoBan Ch02 – Hồi quy logistic · VHT – Logistic & Gradient Descent · AIModern – Mô hình hồi quy · Educational Framework (EDF) · BT05

**Cốt lõi**
- **Hồi quy logistic** cho phân lớp nhị phân:
  - Giả định y ~ Bernoulli, mô hình ŷ = σ(wᵀx).
  - Cực đại log-likelihood ⇔ cực tiểu **Binary Cross-Entropy**: L = −y log ŷ − (1 − y) log(1 − ŷ).
  - Tương đương với cực tiểu cross-entropy, hay KL-divergence, giữa p_data và p_model.
  - Gradient gọn: **∇w L = (ŷ − y)·x**. Không có nghiệm đóng nên phải lặp gradient descent.
- **Đồ thị tính toán:**
  - Ba loại nút: **input**, **parameter**, **compute**.
  - Ví dụ: u = wᵀx → ŷ = σ(u) → L = BCE(ŷ, y).
- **Lan truyền ngược:**
  - Forward tính giá trị; backward tính gradient bằng **chain rule**.
  - Gradient tại một nút = gradient từ trên (upstream) × đạo hàm cục bộ (local).
  - **Nút rẽ nhánh (fan-out > 1) → cộng dồn gradient** (chain rule nhiều biến).
  - Cài đặt: mỗi nút có `.value` và `.grad`; L.grad = 1; duyệt các nút theo thứ tự ngược.
- **Logistic 1D trên đồ thị:**
  - ∂L/∂ŷ = (ŷ − y)/(ŷ(1 − ŷ)).
  - ∂L/∂u = ∂L/∂ŷ · σ(u)(1 − σ(u)) = ŷ − y.
  - ∂L/∂w₀ = ∂L/∂u; ∂L/∂w₁ = ∂L/∂u · x.
- **EDF (Educational Framework):** khung deep learning ~150 dòng NumPy gồm các lớp Input / Parameter / CompNode, hàm Forward(), Backward(), UpdateParameters().
- **Dạng bài:** vẽ đồ thị tính toán cho MLP (đề cũ câu 3.2), lan truyền ngược trên đồ thị.

---

## 07: Perceptron và mạng học sâu
**Tài liệu:** **DLCoBan Ch01 – ANN** · DL07a – Learning Perceptron · DL07b – Deep networks 1 · Sridhar Ch10 – ANN · Thực hành 5 (xây MLP) · BT06

**Cốt lõi**
- **Lịch sử:**
  - McCulloch–Pitts (1943); Hebb (1949); **Rosenblatt – Perceptron (1958)**; ADALINE/LMS (1960).
  - **Minsky & Papert (1969): perceptron 1 tầng không giải được XOR** → "mùa đông AI".
  - Hopfield (1982); backprop (1986).
- **Nơ-ron sinh học → perceptron:** tín hiệu vào xᵢ, trọng số wᵢ, bias b.
  - Bước 1 (cộng): a = Σwᵢxᵢ + b.
  - Bước 2 (so ngưỡng): output = f(a), dùng **hàm bước** ra (1, 0) hoặc (1, −1).
- **Một perceptron = một đường thẳng chia mặt phẳng** → chỉ phân loại được bài toán **tách được tuyến tính**.
  - Ví dụ: sinh viên xuất sắc nếu 0.4x + 0.6y ≥ 9 → w = [0.4, 0.6], bias −9.
  - Bias ≠ 0 để đường biên không bị buộc đi qua gốc tọa độ.
- **MLP 3 tầng** cho bài toán phi tuyến:
  - Tầng 1 tạo các nửa mặt phẳng.
  - Tầng ẩn kết hợp chúng bằng AND / OR / NOT.
  - Càng nhiều nơ-ron thì xấp xỉ được miền càng phức tạp (ví dụ xấp xỉ hình tròn).
- **Ví dụ mẫu trong sách (dạng bài thi):** cho mạng với hàm bước, hỏi với giá trị nào của x₁, x₂ thì mạng kích hoạt.
  - Ví dụ 1.3.2: n₁ = step(x₁ + x₂ − 1.5), n₂ = step(x₁ + x₂ − 0.5), o = step(−2n₁ + n₂ − 0.5).
  - Mạng kích hoạt khi **0.5 ≤ x₁ + x₂ < 1.5**, chính là **XOR** khi x ∈ {0,1}.
- **Luật học perceptron:** chỉ cập nhật khi mẫu bị phân lớp sai: w ← w + η·t·x.
- **Dạng bài:** đề cũ câu 2.1 (từ đường biên x₂ = 2.5x₁ − 3 suy ra perceptron), câu 2.2 (vẽ biên, phân lớp, hàm chi phí J), câu 3.1 (MLP hàm bước, x = (1,1)).

---

## 08: MLP và mạng học sâu
**Tài liệu:** **DLCoBan Ch03 – MLP** · DL08a – Deep Neural Network (MLP) · DL08b – Deep networks 2 · Thực hành 6 (MLP Param Finetune) · BT07 · M02

**Cốt lõi**
- **Logistic regression = mạng 1 nơ-ron:** z = wᵀx + b, a = σ(z), loss cross-entropy, cost J = (1/m)ΣL.
- **Mạng sâu** = MLP nhiều tầng. Mỗi tầng có thể dùng hàm kích hoạt khác nhau (ví dụ tầng ẩn ReLU, tầng ra sigmoid).
- **Hàm kích hoạt** (phải phi tuyến, khả vi, miền ra kiểm soát được):

  | Hàm | Ưu | Nhược |
  |---|---|---|
  | Sigmoid σ(x) = 1/(1 + e⁻ˣ) | ra (0,1), đạo hàm σ(1 − σ) | **triệt tiêu gradient** (σ' ≤ 0.25); **không zero-centered** nên gradient luôn cùng dấu, hội tụ zig-zag |
  | tanh | **zero-centered**, ra (−1,1); tanh(x) = 2σ(2x) − 1 | vẫn triệt tiêu gradient |
  | ReLU max(0, x) | không bão hòa khi x > 0, tính nhanh | **Dying ReLU** (z ≤ 0 thì gradient = 0) |
  | Leaky ReLU / PReLU max(αx, x) | khắc phục dying ReLU | thêm siêu tham số α |

- **Biểu diễn bằng ma trận (vectorization):**
  - Forward: X⁽ⁱ⁾ = f⁽ⁱ⁾(W⁽ⁱ⁾ᵀX⁽ⁱ⁻¹⁾ + b⁽ⁱ⁾).
  - Backward: ∂J/∂W⁽ˡ⁾ = e⁽ˡ⁾·a⁽ˡ⁻¹⁾ᵀ; ∂J/∂b⁽ˡ⁾ = e⁽ˡ⁾.
  - Với sigmoid + cross-entropy: dZ = A − Y; dW = (1/m)X·dZᵀ; db = (1/m)ΣdZ.
- **Vì sao vectorization + GPU** giúp tính song song: đây là lý do mỗi tầng dùng chung một hàm kích hoạt.
- **Dạng bài (bài tập 3.6.x trong sách, M02):** cho trọng số (ví dụ toàn 0.25 hoặc 0.5), x = (0.1, 0.2), nhãn mong muốn → tính output, loss cross-entropy, cập nhật trọng số với η = 0.1. Làm với các tổ hợp kích hoạt tanh / sigmoid / ReLU.

---

## 09: Tối ưu hóa mạng học sâu
**Tài liệu:** **DL09a – Regularization** · **DL09b – Optimization** · [Thực hành] Techniques for Better DL Models

**Cốt lõi: Regularization (giảm overfitting, chấp nhận tăng bias để giảm variance)**
- **Phạt tham số:** L̃ = L + αR(w). Thường chỉ áp cho trọng số, không áp cho bias.
  - **L2 (weight decay):** R = ½‖w‖² → w ← (1 − ηα)w − η∇L. Tương đương MAP với prior Gauss.
  - **L1:** R = ‖w‖₁ → nghiệm **thưa** (nhiều trọng số = 0).
  - Ví dụ x = (1,2,1): w₁ = (0, 0.75, 0) và w₂ = (0.25, 0.5, 0.25) cho cùng output. L2 ưu tiên w₂ (0.375 < 0.5625); L1 ưu tiên w₁ (0.75 < 1).
- **Early stopping:** dừng khi lỗi validation bắt đầu tăng. Là cách regularization phổ biến và rẻ nhất.
- **Ensemble / Bagging:** lỗi trung bình của K mô hình = v/K + (K − 1)c/K, nên hiệu quả nhất khi lỗi các mô hình **không tương quan**.
- **Dropout (μ ≈ 0.5):**
  - Tắt ngẫu nhiên nơ-ron khi train, giống như một ensemble tạo ra "on the fly".
  - Chống co-adaptation (các nơ-ron dựa dẫm vào nhau).
  - Khi test, nhân trọng số với (1 − μ).
- **Data augmentation:** crop, flip, affine, blur, noise, cutout, màu sắc, thời tiết. Phải **giữ nguyên ngữ nghĩa**: lật chữ 'd' hay xoay số '6' sẽ đổi nhãn.

**Cốt lõi: Optimization**
- **Các khó khăn:** loss không lồi (nhiều cực tiểu địa phương), vách dốc (→ **gradient clipping**), điểm yên ngựa, vùng phẳng (sigmoid bão hòa, dead ReLU), thung lũng hẹp.
- **Chọn learning rate:** η quá nhỏ thì học chậm; η quá lớn thì dao động hoặc phân kỳ.
- **Mini-batch SGD:**
  - Gradient ≈ (1/B)Σ∇L_b. Batch càng nhỏ thì càng nhiễu.
  - **1 iteration** = 1 lần cập nhật. **1 epoch** = N/B iteration.
  - Robbins–Monro: hội tụ nếu Σηₜ = ∞ và Ση²ₜ < ∞ (ví dụ ηₜ = η/t).
- **Momentum:** m ← β₁m + (1 − β₁)g; w ← w − ηm (β₁ ≈ 0.9). Là trung bình trượt hàm mũ: giảm dao động, tăng tốc theo hướng đúng. **Nesterov:** tính gradient tại điểm nhìn trước.
- **RMSprop:** v ← β₂v + (1 − β₂)g²; w ← w − ηg/(√v + ε). Mỗi trọng số có bước học riêng.
- **Adam = Momentum + RMSprop** + hiệu chỉnh bias: m̂ = m/(1 − β₁ᵗ), v̂ = v/(1 − β₂ᵗ). Là lựa chọn mặc định.
- **Các phương pháp bậc 2** (Newton, L-BFGS): không dùng cho deep learning vì Hessian quá lớn và nhiễu khi dùng mini-batch.
- **Lịch học (LR schedule):** η/t, mũ ηαᵗ, step decay.
- **Theo dõi quá trình train** qua đường train/val loss để nhận ra underfit, chưa hội tụ, overfit, hay fit tốt.
- **Tìm siêu tham số:** thủ công / grid / random search.
- **Cải thiện dòng gradient:**
  - **Khởi tạo Xavier/He.**
  - **Batch Normalization:** chuẩn hóa theo mean/var của batch rồi thêm γ, β học được.
  - **ResNet:** học phần dư (residual).
- **Pretraining / fine-tuning**, self-supervision, curriculum learning.
- **Gỡ lỗi khi train:**
  - Overfit thử trên 1–10 mẫu trước.
  - Chuẩn hóa dữ liệu; chỉ tính thống kê trên tập train.
  - Xáo trộn dữ liệu; nhớ chuyển chế độ train/eval.
  - Gặp NaN thì giảm η.

---

## 10: Mạng CNN
**Tài liệu:** **DLCoBan Ch05 – CNN** · DL10a – CNN · DL10b – Convolutional neural networks · [Bài tập] Mạng CNN · [Thực hành] CNN Models · BT08

**Cốt lõi**
- **Lịch sử:** Hubel & Wiesel (vỏ não thị giác: simple / complex cell) → Neocognitron (Fukushima, 1980) → **LeCun 1989** (backprop nhận dạng zip code) → GPU giúp CNN bùng nổ.
- **Ý tưởng:** CNN rất mạnh trong việc **trích xuất đặc trưng ẩn (latent features)**. **Chia sẻ trọng số (shared weights)** giúp giảm số tham số rất nhiều so với mạng fully-connected.
- **Phép tích chập:**
  - Trượt bộ lọc (kernel) qua ảnh; tại mỗi vị trí nhân từng phần tử rồi cộng lại.
  - Ví dụ: ảnh 10×10 với bộ lọc 4×4 cho đầu ra **7×7**.
  - Công thức kích thước: **O = ⌊(N + 2P − K)/S⌋ + 1**.
- **Bộ lọc = bộ phát hiện mẫu** (cạnh dọc, cạnh ngang…). Giá trị lớn nhất xuất hiện khi mẫu khớp hoàn toàn.
- **Pooling** (max / average / sum) để giảm kích thước. Max pooling khử nhiễu tốt hơn. Ví dụ 7×7 → 4×4 với cửa sổ 2×2.
- **Feature map** = ghép các kết quả của các bộ lọc. Có thể lặp lại conv + pool để lấy đặc trưng trừu tượng hơn.
- **Số tham số** = (K·K·C_in + 1)·C_out, **không phụ thuộc kích thước ảnh**. Ví dụ: 10 bộ lọc 3×3×3 → (27 + 1)·10 = **280**.
- **Kiến trúc chuẩn:** [Conv → (ReLU) → Pool]×n → Flatten → **Fully Connected** (bắt buộc để tính loss và lan truyền ngược) → softmax / logistic.
- **LeNet-5:**
  - 32×32×1 → conv 5×5 (6 bộ lọc) → 28×28×6 → pool → 14×14×6.
  - → conv 5×5 (16 bộ lọc) → 10×10×16 → pool → 5×5×16 = 400.
  - → FC 120 → FC 84 → softmax.
- **CNN cho NLP (Kim, 2014):**
  - Câu được biểu diễn thành ma trận s×d (embedding).
  - Bộ lọc kích thước h×d với h = 2, 3, 4 (bi-/tri-/4-gram).
  - **1-max pooling** → nối các giá trị → softmax.
  - Siêu tham số trong bài báo: ReLU, h = 3/4/5 mỗi loại 100 bộ lọc, dropout 0.5, batch 50, word2vec 300 chiều.
- **Dạng bài:** tính kích thước output và số tham số theo từng lớp (đề cũ 4.1, 5.1); tích chập + max-pool tính tay (đề cũ 4.2).

---

## 11: Mạng RNN
**Tài liệu:** **DLCoBan Ch06 – RNN** · DL11a – RNN · DL11b – Sequence models · [Tom Yeh] RNN by Hand · [Thực hành] RNN Models · BT09 · M03, M04

**Cốt lõi**
- **Dữ liệu chuỗi:** văn bản, chuỗi thời gian, audio/video. **Thứ tự mang thông tin**, độ dài thay đổi.
  - Ví dụ "Tôi thích ăn phở nhưng không thích ăn bún bò": đổi thứ tự từ thì đổi nghĩa.
- **Các dạng bài toán:**

  | Dạng | Ví dụ |
  |---|---|
  | one-to-many | sinh nhạc, sinh văn bản |
  | many-to-one | phân tích cảm xúc |
  | many-to-many đối xứng | gán nhãn từ loại, thêm dấu tiếng Việt, dự báo giá theo ngày |
  | seq2seq (bất đối xứng) | dịch máy, nhận dạng giọng nói |

- **Vì sao MLP / mô hình tự hồi quy bậc k không đủ:** không có bộ nhớ quá k bước, quá nhiều tham số, không chia sẻ trọng số giữa các bước.
- **RNN (Rumelhart, 1986):** hidden state là bộ nhớ.

  > **a₀ = 0; aᵢ = f(Wₐₓ xᵢ + Wₐₐ aᵢ₋₁ + bₐ); ŷᵢ = g(W_yₐ aᵢ + b_y)**

  - f là tanh hoặc ReLU; g là softmax hoặc sigmoid.
  - **Cùng một bộ trọng số dùng cho mọi bước.**
  - Ở đề cũ, ký hiệu là sₜ = tanh(Uxₜ + Wsₜ₋₁), oₜ = softmax(Vsₜ).
- **Hàm loss:**
  - Many-to-one: chỉ dùng loss ở bước cuối.
  - Các dạng khác: gộp loss các bước (tổng, trung bình, max).
- **BPTT (lan truyền ngược qua thời gian):** gradient phải **cộng qua mọi bước** vì trọng số dùng chung.
  - Công thức có dạng đệ quy Pᵢ = f'·(Wₐₐ·Pᵢ₋₁ + …).
  - Nhân lặp nhiều lần nên dẫn tới **vanishing / exploding gradient**.
- **Ưu điểm:** xử lý độ dài bất kỳ; kích thước mô hình cố định; dùng được thông tin quá khứ; chia sẻ trọng số.
- **Nhược điểm:**
  - Tính tuần tự nên khó song song hóa.
  - "Quên" thông tin xa → khắc phục bằng **LSTM**.
  - Chỉ nhìn về quá khứ → khắc phục bằng **Bidirectional RNN**.
- **Ví dụ tính tay trong sách:** bộ chữ {H, E, L, O} mã hóa one-hot 4 chiều, hidden 3 chiều; Wₐₓ (3×4), Wₐₐ (3×3), W_yₐ (4×3).
  - Forward "H" rồi "E" → ŷ = [.23 .33 .18 .25], mô hình đoán "E" thay vì "L" như mong muốn.
  - Backward: W_yₐ ← W_yₐ − η(ŷ − y)aᵀ.

---

## 12: Mô hình xử lý ngôn ngữ tự nhiên (NLP)
**Tài liệu:** DLCoBan Ch04 – DL for NLP · DL12a – nlp-intro · DL12b – word vectors · DL12c – Introduction to NLP · DL12d – Feature Engineering for NLP · [Thực hành] NLP cho phân lớp văn bản · BT10 · M04

> Phần này tóm tắt theo tiêu đề bài giảng và nội dung NLP được nhắc trong DLCoBan Ch05, Ch07. Mình chưa đọc trọn các slide DL12a–d.

**Cốt lõi**
- **Các tác vụ NLP:** phân loại văn bản, phân tích cảm xúc, nhận dạng giọng nói, dịch máy, gán nhãn từ loại / NER.
- **Biểu diễn văn bản kiểu cổ điển:**
  - **One-hot** (vector |V| chiều, thưa, không mang nghĩa).
  - **Bag-of-Words** (đếm từ, mất thứ tự).
  - **TF-IDF.**
  - **n-gram.**
- **Word embedding (word2vec CBOW / skip-gram, GloVe):**
  - Mỗi từ là một vector đặc d chiều; vector gần nhau ⇔ nghĩa gần nhau.
  - Lớp Embedding E ∈ ℝ^{|V|×d}, có e(w) = one-hotᵀ·E.
- **Tiền xử lý:**
  - Tách từ (tiếng Việt cần tách từ ghép như "bún_bò").
  - Chuẩn hóa; thay token đặc biệt: số → `<NUM>`, từ hiếm → `<UNK>`, `<SOS>`/`<EOS>`.
- **Mô hình cho phân loại văn bản:**
  - MLP trên trung bình embedding (mất thứ tự).
  - **CNN văn bản** (Kim, 2014).
  - **RNN/LSTM** (giữ được thứ tự: phân biệt được "dog bites man" với "man bites dog").
- **Dạng bài:** M04 (RNN many-to-one với one-hot; MLP với bag-of-embeddings); tính ma trận câu, 2-gram, 3-gram + max pooling (bài tập 5.6.4–5.6.5 trong DLCoBan).

---

## 13: Mô hình ngôn ngữ (Language Model)
**Tài liệu:** **DLCoBan Ch07 – Language Model** · DL13a – Language Models · DL13b – NLP · DL13c – RNN for Language Modeling · DL13d – Advanced NLP with spaCy · [Thực hành] NLP Practices · BT11

**Cốt lõi**
- **Mô hình ngôn ngữ** gán xác suất cho chuỗi từ, theo chain rule: **P(w₁…wₙ) = Πᵢ P(wᵢ | w₁…wᵢ₋₁)**.
  - Ứng dụng: dịch máy, sửa chính tả, nhận dạng giọng nói (ví dụ "pear" và "pair" đọc giống nhau).
- **Giả định Markov bậc k:** P(wᵢ | lịch sử) ≈ P(wᵢ | k từ trước).
- **n-gram:**
  - Unigram (các từ độc lập).
  - **Bigram:** P(wᵢ|wᵢ₋₁) = count(wᵢ₋₁, wᵢ)/count(wᵢ₋₁).
  - Trigram, …
  - Ví dụ với `<s> I am Sam </s>`, `<s> Sam I am </s>`, `<s> I do not like green eggs and ham </s>`: P(I|<s>) = 2/3, P(am|I) = 2/3, …
- **Chọn n là một đánh đổi bias – variance:**
  - n nhỏ thì không bắt được phụ thuộc xa ("The man who moves mountain **begins**…").
  - n lớn thì dữ liệu thưa (|V|ⁿ biến cố) → cần **smoothing**.
- **Đánh giá mô hình ngôn ngữ:**
  - Extrinsic: đặt vào tác vụ thật.
  - Intrinsic: **Perplexity** PP = 2^{H(p)}; càng nhỏ càng tốt.
- **RNN Language Model:**
  - x⁽¹⁾ = 0, a⁽⁰⁾ = 0; ŷ⁽ᵗ⁾ = softmax là phân phối của từ tiếp theo.
  - Loss L = −Σₜ Σᵢ yᵢ⁽ᵗ⁾ log ŷᵢ⁽ᵗ⁾.
  - Ví dụ: |V| = 8, hidden 5 → Wₐₐ 5×5, Wₐₓ 8×5, W_ay 5×8.
- **Sinh chuỗi:**
  - Greedy, beam search, hoặc **random sampling** (lấy mẫu theo hàm phân phối tích lũy CDF với số ngẫu nhiên đều U[0,1]).
  - Có thể cho trước vài từ gợi ý ("Thúy Kiều…").
  - Mức từ vs mức ký tự: mức ký tự không sinh ra `<UNK>`, từ vựng nhỏ, nhưng huấn luyện lâu hơn.
  - Ví dụ thực tế: GPT-2.
- **Dùng LM để sửa lỗi:**
  - Xác suất của tiền tố tụt dưới ngưỡng → nghi ngờ từ đó sai.
  - Speech-to-text: chọn ứng viên phát âm gần giống.
  - Image-to-text (OCR): chọn ứng viên nét chữ giống (1/l/I, 9/g/q).
  - Lỗi gõ phím: Edit model (replace / transpose / delete / insert) + **khoảng cách Levenshtein**. Ví dụ "kitten" → "sitting" = 3.

---

## 14–15: Chủ đề nâng cao và ôn tập cuối khóa
**Tài liệu:** Applied_Exercise-1_Regression (14) · **Exercise_Design-NN** (15, 3 file) · M05 – Neural network Design

**Trọng tâm:** **thiết kế mạng nơ-ron cho bài toán cụ thể**, tức là chọn:
- Đầu vào và kích thước.
- Số tầng ẩn, hàm kích hoạt.
- Tầng ra + hàm loss (hồi quy → identity + MSE; nhị phân → sigmoid + BCE; đa lớp → softmax + CE).
- Đa nhiệm (multi-task) / pipeline.
- Chọn RNN / LSTM / Seq2Seq cho dữ liệu chuỗi.

Bài M05 là mẫu điển hình: mô hình 2 đầu ra, phát hiện bất thường, MLP hồi quy, RNN + logistic, LSTM, Seq2Seq.

---

## Bài tập lớn (15%)
| Mã | Đề tài |
|---|---|
| BTL01 | Function Approximation (xấp xỉ hàm bằng mạng nơ-ron) |
| BTL02 | Emotion Recognition (nhận dạng cảm xúc, CNN) |
| BTL03 | Chuyển code từ Keras sang PyTorch |

---

*Nguồn: Google Classroom lớp Học sâu DCT123C3, đọc ngày 05/12/2026. Xem thêm: [on-tap-giua-ky-cuoi-ky.md](on-tap-giua-ky-cuoi-ky.md) · [cheatsheet](cheatsheet/cheatsheet_M01-M05.pdf)*
