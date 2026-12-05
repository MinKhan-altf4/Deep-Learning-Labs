# Định hướng ôn tập Học sâu (841457): giữa kỳ & cuối kỳ

Tổng hợp từ 3 nguồn:

1. **5 tài liệu giảng viên cho**
   - **[S]** Sridhar, *Machine Learning* (Oxford, 2021)
   - **[PT]** *Deep Learning with PyTorch*
   - **[MLM]** *Machine Learning Mastery With Python*
   - **[NL]** *Next-Level Data Science*
   - **[BG]** *Beginner's Guide to Data Science*
2. **Bài tập tính tay M01–M05** và các bài tập BT02–BT11.
3. **Đề thi năm cũ**: 4 trang, 5 câu × 2 điểm, được dùng tài liệu.

> **Giả định về phạm vi.** Phần chia giữa kỳ / cuối kỳ dưới đây được suy ra từ thứ tự các bài BT02→BT11:
> - **Giữa kỳ** ≈ BT02–BT07 + M01–M02.
> - **Cuối kỳ** = toàn môn, trọng tâm CNN, RNN, NLP.
>
> Đề cũ phủ cả môn (từ CRISP-DM tới RNN), nên nhiều khả năng là đề cuối kỳ. Hãy hỏi lại giảng viên phạm vi chính xác.

---

## 1. Đề cũ hỏi gì? (bản đồ câu hỏi → nhóm kiến thức)

| Câu | Nội dung | Dạng | Nhóm |
|---|---|---|---|
| 1.1 | CRISP-DM: điền bước (a), (b) còn thiếu và nêu vai trò | Lý thuyết | A |
| 1.2 | Tính accuracy và vẽ confusion matrix từ y_gt / y_pred | Tính tay | B |
| 2.1 | Perceptron từ đường biên x₂ = 2.5x₁ − 3: thiết kế mạng và viết công thức | Thiết kế | D |
| 2.2 | Perceptron, dữ liệu kiểu AND, hàm chi phí J(θ) = Σ(−t)(wᵀx+b): vẽ biên, phân lớp a, b, c, d | Tính tay | D |
| 3.1 | MLP dùng hàm bước, tính đầu ra neuron 1, 2, 3 với x = (1,1) (kiểu XOR) | Tính tay | D, E |
| 3.2 | Vẽ đồ thị tính toán (computation graph) cho MLP 2 lớp, ảnh 10×10 → softmax 10 lớp | Vẽ / thiết kế | E |
| 4.1 | CNN: ảnh 128×128×3, 32 bộ lọc 3×3, stride 2, padding 1 → tính kích thước | Tính tay | G |
| 4.2 | Phép convolution 3×3 (padding 0) rồi max-pool 2×2 trên ma trận 4×4 | Tính tay | G |
| 5.1 | Bảng kích thước output và số tham số Conv2D → ReLU → MaxPool → Flatten → Dense → Dense | Tính tay | G |
| 5.2 | Công thức RNN: sₜ (tanh) và oₜ (softmax) | Công thức | H |

**Nhận xét:** khoảng 70% điểm là **tính tay theo công thức** (giống các bài M), khoảng 30% là lý thuyết ngắn hoặc vẽ sơ đồ. Không có câu viết code.

---

## 2. Các nhóm kiến thức cần ôn (xếp theo mức ưu tiên)

Mức ưu tiên: ★★★ chắc chắn có trong đề · ★★ rất có thể có · ★ đọc lướt.

### Nhóm A — Quy trình ML & hiểu dữ liệu · ★★ · Giữa kỳ + Cuối kỳ
- **CRISP-DM có 6 bước:**
  1. Business Understanding
  2. **Data Understanding**
  3. **Data Preparation**
  4. Modeling
  5. Evaluation
  6. Deployment

  Cần nêu được vai trò của từng bước. Hai mũi tên ngược thường được hỏi: Business ↔ Data Understanding, và Data Preparation ↔ Modeling.
- Các loại học: có giám sát, không giám sát, bán giám sát, tăng cường. Phân biệt phân loại với hồi quy.
- Kiểu dữ liệu (định danh, thứ bậc, khoảng, tỉ lệ), thống kê mô tả, giá trị thiếu (missing values) và cách điền (imputation), ngoại lai (outlier), độ lệch (skew).
- Tiền xử lý: rescale (min-max), standardize (z-score), normalize, one-hot encoding, chọn đặc trưng, PCA.
- **Nguồn đọc:** [S] ch.1 (mục 1.6, quy trình ML/CRISP-DM), ch.2 · [MLM] ch.4–8 · [BG] ch.1–2, 5, 13–14 · [NL] ch.5, 11 · bài **BT02**.

### Nhóm B — Đánh giá mô hình · ★★★ · Giữa kỳ + Cuối kỳ
- **Ma trận nhầm lẫn:** TP, TN, FP, FN. Tính Accuracy, Precision, Recall, F1. Chú ý quy ước hàng = thực tế, cột = dự đoán.
- Chỉ số hồi quy: MAE, MSE, RMSE, R².
- Chia dữ liệu train/validation/test, k-fold cross-validation, LOOCV. Overfitting/underfitting, bias–variance, rò rỉ dữ liệu.
- **Nguồn đọc:** [MLM] ch.9–10 · [NL] ch.2, 4 · [PT] ch.9 · bài **BT03**.

### Nhóm C — Hồi quy & Gradient Descent · ★★★ · Giữa kỳ
- Hồi quy tuyến tính ŷ = wx + b, MSE, gradient, cập nhật tham số (**M01**).
- Batch GD, SGD, mini-batch (**M03**). Ảnh hưởng của learning rate.
- Hồi quy logistic (sigmoid + BCE). Regularization: Ridge (L2), Lasso (L1), Elastic Net.
- **Nguồn đọc:** [S] ch.5 · [NL] ch.1, 6–7, 10 · [PT] ch.4 · bài **BT04**, **M01**, **M03**.

### Nhóm D — Perceptron & đường biên quyết định · ★★★ · Giữa kỳ (đề cũ có 3 câu)
- Neuron nhân tạo: s = wᵀx + b, hàm bước τ(s). Lưu ý hai dạng hàm bước: ra {+1, −1} hoặc {1, 0}.
- **Từ đường biên ra trọng số:** từ x₂ = 2.5x₁ − 3 viết lại thành 2.5x₁ − x₂ − 3 = 0, nên w = ±[2.5, −1] và b = ∓3. Chọn dấu sao cho phía của lớp +1 có s ≥ 0: thử một điểm của lớp +1 trên hình.
- **Từ trọng số ra đường biên:** w₁x₁ + w₂x₂ + b = 0. Vẽ bằng cách tìm 2 giao điểm với trục.
- Luật học perceptron: w ← w + η·t·x khi phân lớp sai. Hàm chi phí perceptron J = Σ_{sai}(−t)(wᵀx + b).
- AND, OR là bài toán tách được tuyến tính. **XOR không tách được tuyến tính**, cần MLP 2 lớp (ví dụ n₁ = AND, n₂ = OR, đầu ra = OR ∧ ¬AND).
- Delta rule.
- **Nguồn đọc:** [S] mục 10.3–10.4 (Perceptron, XOR, Delta rule) · bài **BT06**.

### Nhóm E — MLP, đồ thị tính toán & lan truyền ngược · ★★★ · Giữa kỳ + Cuối kỳ
- Kích thước ma trận, đếm tham số. Forward/backward qua đồ thị tính toán, quy tắc chuỗi (chain rule).
- **Vẽ đồ thị tính toán:** mỗi phép toán (matmul, +, ReLU, softmax) là một nút; tham số W, b là lá đầu vào; ghi kích thước trên từng cạnh. Đề 3.2 có lỗi đánh máy y = softmax(x), đúng phải là softmax(z).
- Chọn tầng ra và hàm loss: identity + MSE, sigmoid + BCE, softmax + CE.
- **Nguồn đọc:** [S] mục 10.5–10.6 · [PT] ch.5–8, 10–12, 14–15 · bài **BT05**, **BT07**, **M02**, **M03**, **M05**.

### Nhóm F — Kỹ thuật huấn luyện mạng sâu · ★★ · Cuối kỳ
- Hàm kích hoạt (sigmoid, tanh, ReLU, Leaky ReLU, softmax) và hiện tượng vanishing gradient.
- Hàm loss. Regularization: L1/L2, dropout, early stopping.
- Optimizer: SGD, Momentum, Adam. Lập lịch learning rate, batch/epoch, grid search siêu tham số.
- **Nguồn đọc:** [PT] ch.14–21, 23 · [S] mục 16.1–16.3.

### Nhóm G — CNN · ★★★ · Cuối kỳ (đề cũ có 3 câu, khoảng 3 điểm)
- **Kích thước đầu ra:** O = ⌊(N + 2P − K)/S⌋ + 1. Độ sâu đầu ra = số bộ lọc. Mỗi bộ lọc có độ sâu = số kênh đầu vào.
- **Số tham số Conv2D** = (K·K·C_in + 1)·C_out. Pooling, ReLU, Flatten có 0 tham số. Dense = (n_in + 1)·n_out.
- Tự tính phép tích chập (convolution/cross-correlation) với padding 0, sau đó max-pool/average-pool.
- Các khái niệm: stride, padding "valid"/"same", receptive field, LeNet-5, transfer learning.
- **Nguồn đọc:** [PT] ch.24–26 · [S] mục 16.4–16.5 · bài **BT08**.

### Nhóm H — RNN, LSTM, GRU · ★★★ · Cuối kỳ
- sₜ = tanh(U·xₜ + W·sₜ₋₁ + b), oₜ = softmax(V·sₜ + c). Phải dùng đúng ký hiệu U, V, W theo hình của đề.
- Unfold (trải mạng theo thời gian), tham số dùng chung qua các bước, các kiểu many-to-one / many-to-many.
- BPTT, vanishing/exploding gradient. Các cổng của LSTM, c_t và h_t. GRU.
- **Nguồn đọc:** [S] mục 16.7–16.8 · [PT] ch.24, 27 · bài **BT09**, **M03**, **M04**, **M05**.

### Nhóm I — NLP & mô hình ngôn ngữ · ★★ · Cuối kỳ
- One-hot, embedding, bag-of-embeddings.
- Phân loại văn bản bằng RNN, Seq2Seq (teacher forcing, nút thắt thông tin), attention.
- Mô hình ngôn ngữ n-gram / RNN-LM, perplexity, sinh văn bản bằng LSTM.
- **Nguồn đọc:** [PT] ch.28 · bài **BT10**, **BT11**, **M04**, **M05**.

### Nhóm J — ML cổ điển trong sách · ★ · Đọc lướt
- kNN, Naive Bayes, cây quyết định (entropy, information gain), SVM, ensemble (bagging, random forest, boosting), k-means.
- Đây là môn Học sâu, đề cũ không hỏi phần này. Chỉ cần nắm định nghĩa để trả lời nếu có câu trắc nghiệm hoặc câu ngắn.
- **Nguồn đọc:** [S] ch.4, 6, 8, 11–13 · [NL] ch.12–18 · [MLM] ch.11–16.

---

## 3. Gợi ý lời giải đề cũ (để tự kiểm tra sau khi làm)

> Số liệu được đọc từ ảnh chụp đề. Hãy đối chiếu lại với đề gốc trước khi tin hoàn toàn.

**1.1 — CRISP-DM.**
- (a) **Data Understanding**: thu thập dữ liệu, mô tả, khám phá (EDA), kiểm tra chất lượng (thiếu, nhiễu, ngoại lai).
- (b) **Data Preparation**: làm sạch, chọn và biến đổi đặc trưng, mã hóa, chuẩn hóa, tạo tập train/test. Đây thường là bước tốn nhiều thời gian nhất.

**1.2 — Ma trận nhầm lẫn** (15 mẫu, lớp dương = 1):

|  | Dự đoán 1 | Dự đoán 0 |
|---|---|---|
| **Thực tế 1** | TP = 6 | FN = 3 |
| **Thực tế 0** | FP = 4 | TN = 2 |

- Accuracy = (6 + 2)/15 = **0.533**
- Precision = 6/10 = 0.6
- Recall = 6/9 = 0.667
- F1 = 0.632

**2.1 — Perceptron từ đường biên.**
- Đường biên: 2.5x₁ − x₂ − 3 = 0.
- Trên hình, lớp +1 nằm phía trên đường thẳng (x₂ lớn hơn), nên chọn w = [−2.5, 1], b = 3.
- Công thức mạng: y = τ(−2.5x₁ + x₂ + 3).
- Kiểm tra bằng một điểm: (0, 0) cho s = 3 ≥ 0 → +1. Nếu (0, 0) thuộc lớp −1 trên hình thì đổi dấu toàn bộ w và b.

**2.2 — Perceptron trên dữ liệu kiểu AND.** Với w₀ = (−0.5, 1), b₀ = 0.5 thì s = −0.5x₁ + x₂ + 0.5. Đường biên là x₂ = 0.5x₁ − 0.5, đi qua (1, 0) và (0, −0.5).

| Điểm | s | Dự đoán | Nhãn t | Kết quả |
|---|---|---|---|---|
| a (0,0) | 0.5 | +1 | −1 | sai |
| b (0,1) | 1.5 | +1 | −1 | sai |
| c (1,0) | 0 | +1 (vì s ≥ 0) | −1 | sai |
| d (1,1) | 1.0 | +1 | +1 | đúng |

J(θ₀) = 0.5 + 1.5 + 0 = 2.0.

**3.1 — MLP với hàm bước.**
- Đọc trọng số và bias trên từng cạnh của hình, rồi tính sᵢ = Σ wx + b và nᵢ = τ(sᵢ) theo thứ tự neuron 1 → 2 → 3. Neuron 3 nhận đầu vào là n₁ và n₂.
- Cấu trúc này là mạng XOR kinh điển: n₁ ≈ AND (bias −1.5), n₂ ≈ OR (bias −0.5).
- Với x = (1, 1): kết quả XOR = 0.
- Ảnh chụp mờ nên cần kiểm tra lại các trọng số trước khi kết luận.

**3.2 — Kích thước trong đồ thị tính toán.**
- x: 10×10 → n: 100×1
- W⁽¹⁾: H×100, b⁽¹⁾: H, m và h: H×1
- W⁽²⁾: 10×H, b⁽²⁾: 10, z và y: 10×1

**4.1 — Kích thước sau lớp convolution.**
- O = ⌊(128 + 2 − 3)/2⌋ + 1 = **64**.
- Đầu ra 64×64×32. Mỗi bộ lọc có kích thước 3×3×3.
- Gán vào hình: độ sâu của bộ lọc = 3; hai cạnh của khối đầu ra = 64 và 32.

**4.2 — Convolution rồi max-pool.**
- Phép convolution cho bản đồ 2×2: [[2.5, −1.5], [2.25, −0.75]].
- Max-pool 2×2 → **2.5**.

**5.1 — Kích thước và số tham số từng lớp.**

| Lớp | Kích thước output | Số tham số |
|---|---|---|
| Input | 28×28×1 | 0 |
| Conv2D (64, 3×3, valid) | 26×26×64 | (9·1 + 1)·64 = **640** |
| ReLU | 26×26×64 | 0 |
| MaxPooling2D | 13×13×64 | 0 |
| Flatten | 10816 | 0 |
| Dense-1 (128) | 128 | 10816·128 + 128 = **1 384 576** |
| Dense-2 (10) | 10 | 128·10 + 10 = **1 290** |
| **Tổng** |  | **1 386 506** |

**5.2 — Công thức RNN.**
- sₜ = tanh(U·xₜ + W·sₜ₋₁ + b_s)
- oₜ = softmax(V·sₜ + b_o)
- s₀ = 0. U, V, W dùng chung cho mọi bước t.

---

## 4. Kế hoạch ôn đề xuất

| Đợt | Nội dung | Luyện tập |
|---|---|---|
| Giữa kỳ — tuần 1 | Nhóm A, B (CRISP-DM, ma trận nhầm lẫn, các chỉ số) | Đề 1.1, 1.2; BT02, BT03 |
| Giữa kỳ — tuần 2 | Nhóm C, D (GD, perceptron, đường biên, XOR) | M01, M03 phần A; đề 2.1, 2.2, 3.1; BT04, BT06 |
| Giữa kỳ — tuần 3 | Nhóm E (MLP, đồ thị tính toán, lan truyền ngược) | M02; đề 3.2; BT05, BT07 |
| Cuối kỳ — tuần 1 | Nhóm G (CNN) | Đề 4.1, 4.2, 5.1; BT08; tự đổi số trong đề rồi giải lại |
| Cuối kỳ — tuần 2 | Nhóm H, I (RNN, LSTM, Seq2Seq, LM) | M03 phần B, M04, M05; đề 5.2; BT09–BT11 |
| Cuối kỳ — tuần 3 | Nhóm F và tổng ôn | Làm lại toàn bộ đề cũ trong 90 phút, có dùng cheat sheet |
