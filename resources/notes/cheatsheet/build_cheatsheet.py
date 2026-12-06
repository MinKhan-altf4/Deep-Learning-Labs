# -*- coding: utf-8 -*-
"""Sinh file cheatsheet_M01-M05.html (4 trang A4) từ nội dung các bài M01–M05.
Chạy:  python build_cheatsheet.py   -> rồi in ra PDF bằng Edge/Chrome (A4, lề nhỏ, bỏ header/footer).
"""
import math, os

HERE = os.path.dirname(os.path.abspath(__file__))
sig = lambda x: 1 / (1 + math.exp(-x))
f4 = lambda v: f"{v:.4f}"

# ---------- Bảng giá trị ----------
rows = []
for k in range(0, 31):
    x = k / 10
    s = sig(x)
    t = math.tanh(x)
    rows.append(
        f"<tr><td><b>{x:.1f}</b></td><td>{math.exp(x):.4f}</td><td>{math.exp(-x):.4f}</td>"
        f"<td>{f4(s)}</td><td>{f4(1-s)}</td><td>{f4(s*(1-s))}</td><td>{f4(t)}</td><td>{f4(1-t*t)}</td></tr>"
    )
VALUE_TABLE = (
    "<table class='num'><tr><th>x</th><th>eˣ</th><th>e⁻ˣ</th><th>σ(x)</th><th>σ(−x)</th>"
    "<th>σ′(x)</th><th>tanh x</th><th>1−tanh²</th></tr>" + "".join(rows) + "</table>"
)

lnrows = []
for a in range(0, 10):
    cells = []
    for b in range(0, 10):
        p = (a * 10 + b) / 100
        cells.append("<td>–</td>" if p == 0 else f"<td>{-math.log(p):.3f}</td>")
    lnrows.append(f"<tr><th>{a/10:.1f}</th>" + "".join(cells) + "</tr>")
LN_TABLE = (
    "<table class='num ln'><tr><th>p</th>" + "".join(f"<th>+.0{b}</th>" for b in range(10)) + "</tr>"
    + "".join(lnrows) + "</table>"
)

extra_rows = "".join(
    f"<tr><td><b>{x}</b></td><td>{math.exp(x):.3f}</td><td>{f4(sig(x))}</td><td>{f4(math.tanh(x))}</td></tr>"
    for x in [3.5, 4, 4.5, 5, 6]
)
EXTRA_TABLE = ("<table class='num'><tr><th>x</th><th>eˣ</th><th>σ(x)</th><th>tanh x</th></tr>"
               + extra_rows + "</table>")

HTML = r"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8">
<title>Cheat sheet Học sâu – M01→M05</title>
<style>
@page { size: A4; margin: 6mm 6mm 6mm 6mm; }
* { box-sizing: border-box; }
body { font-family: "Segoe UI", Arial, sans-serif; font-size: 8.13pt; line-height: 1.22; overflow-wrap: break-word; margin: 0; color:#111; }
.page { width: 198mm; height: 284.5mm; column-count: 3; column-gap: 3mm; column-rule: 0.3pt solid #bbb;
        column-fill: auto; page-break-after: always; overflow: hidden; }
.page:last-child { page-break-after: auto; }
h1 { column-span: all; font-size: 10.05pt; margin: 0 0 1.5mm 0; padding: 1mm 2mm; background:#1f3a5f; color:#fff; }
h1 small { font-weight: normal; font-size: 7.43pt; }
h2 { font-size: 8.74pt; margin: 1.6mm 0 0.6mm 0; padding: 0.4mm 1.2mm; background:#dbe7f5; border-left: 2.2pt solid #1f3a5f; break-after: avoid; }
h3 { font-size: 8.13pt; margin: 1mm 0 0.3mm 0; color:#1f3a5f; break-after: avoid; }
p { margin: 0.4mm 0; }
ul, ol { margin: 0.3mm 0 0.5mm 0; padding-left: 3.3mm; }
li { margin: 0.1mm 0; }
.f { font-family: "Cambria Math", Cambria, "Times New Roman", serif; font-size: 8.57pt; background:#f6f6f6;
     border:0.3pt solid #ddd; padding: 0.5mm 1mm; margin: 0.5mm 0; break-inside: avoid; }
.f div { margin: 0.15mm 0; }
.m { font-family: "Cambria Math", Cambria, "Times New Roman", serif; font-size: 8.57pt; }
.warn { background:#fff3d6; border-left: 2pt solid #e0a100; padding: 0.4mm 1mm; margin: 0.6mm 0; break-inside: avoid; }
.ex, .f { overflow-wrap: anywhere; }
#p4 { column-count: 2; }
table.num td, table.num th { white-space: nowrap; overflow-wrap: normal; }
.ex { background:#eef7ee; border-left: 2pt solid #3a8a3a; padding: 0.4mm 1mm; margin: 0.6mm 0; break-inside: avoid; }
table { border-collapse: collapse; width: 100%; margin: 0.5mm 0; break-inside: avoid; }
td, th { border: 0.3pt solid #999; padding: 0.15mm 0.6mm; vertical-align: top; }
th { background: #eef2f7; }
table.num td, table.num th { text-align: right; font-size: 6.99pt; padding: 0 0.6mm; font-variant-numeric: tabular-nums; }
table.ln td, table.ln th { font-size: 6.38pt; padding: 0 0.3mm; }
b.k { color:#b00020; }
.small { font-size: 7.34pt; }
.big { font-size: 9.6pt; }
.big .f, .big .m { font-size: 10.1pt; }
.big .small { font-size: 8.7pt; }
.big h2 { font-size: 10.3pt; }
.big table.num td, .big table.num th { font-size: 8.2pt; }
.big pre { font-size: 8.6pt; margin: 1mm 0; }
</style></head><body>

<!-- =========================== TRANG 1 =========================== -->
<div class="page" id="p1">
<h1>CHEAT SHEET HỌC SÂU (cuối kỳ) — Phạm Trần Minh Khang · 3123411143 · DCT123C3 <small>| tờ 1/8: quy trình làm bài, hàm kích hoạt, loss, GD/SGD, perceptron</small></h1>

<h2>0. Quy trình làm 1 bài tính tay (luôn theo thứ tự)</h2>
<ol>
<li><b>Ghi kích thước</b> mọi vector/ma trận (x, W, b, z, a, ŷ). Kiểm tra W⁽ˡ⁾ là (n_out × n_in).</li>
<li><b>Forward</b> lập bảng: z = Wx + b → a = f(z) → … → ŷ. Ghi cả z (cần cho đạo hàm).</li>
<li><b>Loss</b>: đúng công thức đề cho (có ½ không? chia N không?).</li>
<li><b>δ đầu ra</b> = ∂L/∂z_out (xem mục 3).</li>
<li><b>Backward</b>: ∂L/∂W = δ·aᵀ(tầng trước), ∂L/∂b = δ, truyền δ ngược.</li>
<li><b>Cập nhật đồng thời</b>: θ ← θ − η·∂L/∂θ (tính hết gradient bằng tham số CŨ rồi mới cập nhật).</li>
<li><b>Kiểm tra</b>: forward lại → loss phải giảm; ghi kết luận (ngưỡng 0.5 → lớp 0/1, argmax → lớp).</li>
<li>Trả lời phần “nhận xét/giải thích” bằng mẫu ở tờ 4.</li>
</ol>
<div class="warn"><b>Bẫy dấu:</b> e = ŷ − y (âm khi dự đoán thấp) ⇒ gradient âm ⇒ θ <b>tăng</b> (trừ cho số âm). θ_mới = θ − η·g = θ + η·|g| khi g&lt;0.</div>

<h2>1. Hàm kích hoạt &amp; đạo hàm</h2>
<table>
<tr><th>Hàm</th><th>f(z)</th><th>f′(z)</th><th>Miền ra / dùng khi</th></tr>
<tr><td>Identity</td><td class="m">z</td><td class="m">1</td><td>(−∞,∞) · hồi quy</td></tr>
<tr><td>Sigmoid σ</td><td class="m">1/(1+e⁻ᶻ)</td><td class="m">σ(1−σ) = ŷ(1−ŷ) ≤ 0.25</td><td>(0,1) · nhị phân, cổng LSTM</td></tr>
<tr><td>tanh</td><td class="m">(eᶻ−e⁻ᶻ)/<br>(eᶻ+e⁻ᶻ)</td><td class="m">1 − tanh²z ≤ 1</td><td>(−1,1) · RNN/LSTM</td></tr>
<tr><td>ReLU</td><td class="m">max(0,z)</td><td class="m">1 nếu z&gt;0; 0 nếu z≤0</td><td>[0,∞) · tầng ẩn</td></tr>
<tr><td>Softmax</td><td class="m">e^{z_k}/<br>Σⱼe^{z_j}</td><td class="m">(với CE) ŷ − y</td><td>phân phối K lớp, Σ=1</td></tr>
</table>
<div class="f">
<div>σ(0)=0.5 · σ(−z)=1−σ(z) · tanh(−z)=−tanh z · tanh(0)=0 · σ′(0)=0.25 (max)</div>
<div>Chứng minh σ′: σ=(1+e⁻ᶻ)⁻¹ ⇒ σ′ = e⁻ᶻ/(1+e⁻ᶻ)² = σ·(1−σ)</div>
<div>tanh(z) = 2σ(2z) − 1 · Softmax ổn định: trừ max(z) trước khi lấy e mũ (kết quả không đổi)</div>
</div>
<p class="small">ReLU′(0): quy ước = 0 (M05 dùng ReLU(0)=0). Nếu z≤0 ⇒ neuron “chết” tại mẫu đó: δ=0, hàng tương ứng của ∂L/∂W bằng 0.</p>

<h2>2. Chọn tầng ra + hàm mất mát</h2>
<table>
<tr><th>Bài toán</th><th>Tầng ra</th><th>Loss</th></tr>
<tr><td>Hồi quy (y ∈ ℝ, có thể âm)</td><td>1 neuron, identity</td><td>MSE (MAE/Huber nếu ngoại lai)</td></tr>
<tr><td>Nhị phân (spam?)</td><td>1 neuron, sigmoid → P(y=1)</td><td>BCE</td></tr>
<tr><td>K lớp loại trừ</td><td>K neuron, softmax</td><td>Categorical CE (one-hot)</td></tr>
<tr><td>Đa nhãn (nhiều nhãn cùng đúng)</td><td>K sigmoid độc lập</td><td>Tổng K BCE</td></tr>
<tr><td>Đa nhiệm (M05-B1)</td><td>2 đầu: identity + sigmoid</td><td>L = L_MSE + λ·L_BCE</td></tr>
</table>
<div class="f">
<div><b>MSE</b>: L = (1/N)Σ(ŷᵢ−yᵢ)² · (1 mẫu) L = (ŷ−y)² <i>hoặc</i> ½(ŷ−y)²</div>
<div><b>BCE</b>: L = −[y·ln ŷ + (1−y)·ln(1−ŷ)] → y=1: −ln ŷ ; y=0: −ln(1−ŷ)</div>
<div><b>CE</b>: L = −Σₖ yₖ ln ŷₖ = −ln ŷ_(lớp đúng)</div>
<div><b>MAE</b> = (1/N)Σ|ŷ−y| · <b>RMSE</b> = √MSE · <b>R²</b> = 1 − Σ(y−ŷ)²/Σ(y−ȳ)²</div>
</div>
<div class="warn"><b>Không dùng sigmoid/ReLU cho hồi quy</b> khi y có thể âm hoặc &gt;1: sigmoid ép về (0,1), ReLU cắt giá trị âm. VD y=3,5,7 → sigmoid tiệm cận 1, MSE không xuống dưới (2²+4²+6²)/3 = 18.67.</div>

<h2>3. δ đầu ra = ∂L/∂z_out (công thức “vàng”)</h2>
<table>
<tr><th>Tầng ra + Loss</th><th>δ = ∂L/∂z</th></tr>
<tr><td>identity + ½(ŷ−y)²</td><td class="m"><b>ŷ − y</b></td></tr>
<tr><td>identity + (ŷ−y)²</td><td class="m"><b>2(ŷ − y)</b></td></tr>
<tr><td>identity + MSE trung bình N mẫu</td><td class="m">(2/N)(ŷᵢ − yᵢ) mỗi mẫu</td></tr>
<tr><td>sigmoid + MSE (y−ŷ)²</td><td class="m"><b>2(ŷ−y)·ŷ(1−ŷ)</b> ← có thêm σ′</td></tr>
<tr><td>sigmoid + BCE</td><td class="m"><b>ŷ − y</b> (σ′ triệt tiêu)</td></tr>
<tr><td>softmax + CE (one-hot)</td><td class="m"><b>ŷ − y</b> (vector K×1)</td></tr>
</table>
<p class="small">Lớp đúng có δ âm → gradient descent kéo logit lớp đúng lên, các lớp còn lại δ dương → bị đẩy xuống.</p>

<h2>4. Một neuron: Batch GD (M01)</h2>
<div class="f">
<div>ŷᵢ = wxᵢ + b,  eᵢ = ŷᵢ − yᵢ,  L = MSE = (1/N)Σeᵢ²</div>
<div><b>∂L/∂w = (2/N)Σ eᵢxᵢ</b>    <b>∂L/∂b = (2/N)Σ eᵢ</b></div>
<div>Sigmoid: ŷᵢ = σ(wxᵢ+b) ⇒ ∂L/∂w = (2/N)Σ eᵢ·ŷᵢ(1−ŷᵢ)·xᵢ ;  ∂L/∂b = (2/N)Σ eᵢ·ŷᵢ(1−ŷᵢ)</div>
<div>w ← w − η·∂L/∂w ,  b ← b − η·∂L/∂b  (1 lần cập nhật / epoch)</div>
</div>
<p><b>Bảng mẫu:</b> i | xᵢ | yᵢ | ŷᵢ | eᵢ | eᵢ² | eᵢxᵢ | (σ′ᵢ) | eᵢσ′ᵢ | eᵢσ′ᵢxᵢ → dòng TỔNG.</p>
<div class="ex"><b>Đáp số mẫu</b> (1,3),(2,5),(3,7), w=b=0, η=0.01:<br>
Tuyến tính: e=(−3,−5,−7), MSE=27.667, Σeᵢxᵢ=−34, Σe=−15 → g_w=−22.667, g_b=−10 → w=0.2267, b=0.1 (MSE→21.87).<br>
Sigmoid: ŷ=0.5, e=(−2.5,−4.5,−6.5), MSE=22.917, σ′=0.25 → g_w=−5.167, g_b=−2.25 → w=0.0517, b=0.0225 (MSE→22.60).</div>

<h2>5. SGD (M03) &amp; so sánh</h2>
<div class="f">
<div>Mỗi bước 1 mẫu (xᵢ,yᵢ): L = eᵢ² ⇒ <b>∂L/∂w = 2eᵢxᵢ, ∂L/∂b = 2eᵢ</b></div>
<div>(nếu L = ½e² ⇒ eᵢxᵢ và eᵢ) · Sigmoid: ∂L/∂w = 2e·ŷ(1−ŷ)·x</div>
<div>Mini-batch B mẫu: gradient = (2/B)Σ_{i∈B} eᵢxᵢ</div>
</div>
<div class="ex"><b>Đáp số mẫu SGD</b> η=0.01: B1 (1,3): e=−3,L=9,g=(−6,−6) → w=b=0.06 · B2 (2,5): ŷ=0.18,e=−4.82,L=23.2324,g_w=−19.28,g_b=−9.64 → w=0.2528,b=0.1564 · B3 (3,7): ŷ=0.9148,e=−6.0852,L=37.0297,g_w=−36.5112,g_b=−12.1704 → w=0.6179,b=0.2781. Sigmoid mẫu (1,3): g=−1.25 → w=b=0.0125.</div>
<table>
<tr><th></th><th>Batch GD</th><th>SGD</th><th>Mini-batch</th></tr>
<tr><td>Gradient</td><td>trung bình N mẫu</td><td>1 mẫu</td><td>B mẫu</td></tr>
<tr><td>Cập nhật/epoch</td><td>1</td><td>N</td><td>N/B</td></tr>
<tr><td>Quỹ đạo</td><td>mượt, ổn định</td><td>nhiễu, zigzag</td><td>trung gian</td></tr>
<tr><td>Bộ nhớ/bước</td><td>lớn</td><td>rất nhỏ</td><td>vừa, tận dụng GPU</td></tr>
</table>
<p class="small">SGD nhiễu vì gradient 1 mẫu chỉ là ước lượng ngẫu nhiên của gradient thật. SGD có thể nhanh hơn (theo số epoch) khi dữ liệu lớn/các mẫu “đồng thuận” — VD sau 1 epoch SGD: w=0.618 so với Batch GD: w=0.227. Nhiễu còn giúp thoát cực tiểu nông/điểm yên ngựa.</p>


<h2>P. Perceptron &amp; đường biên quyết định</h2>
<div class="f">
<div>s = wᵀx + b = w₁x₁ + w₂x₂ + b ;  y = τ(s) = +1 nếu s ≥ 0, ngược lại −1 (hoặc 0)</div>
<div><b>Đường biên</b>: w₁x₁ + w₂x₂ + b = 0 · giao trục: x₁ = −b/w₁, x₂ = −b/w₂</div>
<div><b>Đường → trọng số</b>: x₂ = ax₁ + c ⇔ ax₁ − x₂ + c = 0 ⇒ w = ±[a, −1], b = ±c</div>
<div><b>Luật học</b> (mẫu sai): w ← w + η·t·x ; b ← b + η·t</div>
<div><b>Chi phí</b>: J(θ) = Σ_{x∈Y sai} (−t)(wᵀx + b) ≥ 0 ; ∂J/∂w = −Σ t·x ; ∂J/∂b = −Σ t</div>
</div>
<p class="small"><b>Chọn dấu</b>: thử 1 điểm của lớp +1 trên hình → phải có s ≥ 0; nếu không thì đổi dấu cả w và b. VD x₂ = 2.5x₁ − 3, lớp +1 phía trên ⇒ w = [−2.5, 1], b = 3, y = τ(−2.5x₁ + x₂ + 3).</p>
<table>
<tr><th>Cổng (τ ∈ {0,1})</th><th>s</th></tr>
<tr><td>AND</td><td class="m">x₁ + x₂ − 1.5</td></tr>
<tr><td>OR</td><td class="m">x₁ + x₂ − 0.5</td></tr>
<tr><td>NOT</td><td class="m">−x + 0.5</td></tr>
<tr><td>XOR (2 lớp)</td><td class="m">n₁=AND, n₂=OR, y=τ(n₂ − n₁ − 0.5)</td></tr>
</table>
<p class="small"><b>XOR không tách tuyến tính</b> ⇒ 1 perceptron không giải được, cần MLP (tầng ẩn). MLP hàm bước: tính lần lượt neuron 1 → 2 → 3, mỗi neuron sᵢ = Σwx + b rồi τ. XOR(1,1): n₁=1, n₂=1 → s=−0.5 → 0.</p>
<div class="ex"><b>Đề cũ 2.2</b> w₀=(−0.5,1), b₀=0.5: s=−0.5x₁+x₂+0.5; biên x₂=0.5x₁−0.5 qua (1,0),(0,−0.5). a(0,0): s=0.5→+1 ✗; b(0,1): 1.5→+1 ✗; c(1,0): 0→+1 ✗; d(1,1): 1→+1 ✓ (t=−1,−1,−1,+1). J = 0.5+1.5+0 = 2.0.</div>

<h2>6. Thuật ngữ, chuẩn hóa, optimizer</h2>
<ul>
<li><b>Epoch</b> = 1 lượt qua toàn bộ N mẫu; <b>iteration</b> = 1 lần cập nhật; số iteration/epoch = ⌈N/B⌉.</li>
<li><b>Chuẩn hóa</b>: z-score x′=(x−μ)/σ; min-max x′=(x−min)/(max−min). Tính μ,σ chỉ trên tập train.</li>
<li><b>Leaky ReLU</b>: f=max(αz,z), f′=α khi z&lt;0 (tránh dying ReLU).</li>
</ul>
<div class="f">
<div><b>L2</b>: L′ = L + (λ/2)‖w‖² ⇒ g′ = g + λw ⇒ w ← w(1−ηλ) − ηg (weight decay)</div>
<div><b>Momentum</b>: v ← βv + g ;  θ ← θ − ηv  (β≈0.9)</div>
<div><b>Adam</b>: m ← β₁m+(1−β₁)g ; v ← β₂v+(1−β₂)g² ; m̂=m/(1−β₁ᵗ), v̂=v/(1−β₂ᵗ) ; θ ← θ − η·m̂/(√v̂+ε)</div>
<div>Bước 1 của Adam: m̂=g, v̂=g² ⇒ bước ≈ η·sign(g)</div>
</div>
<p class="small"><b>Khởi tạo</b>: 1 neuron khởi tạo 0 được (M01), nhưng MLP mà mọi trọng số = 0 thì các neuron ẩn đối xứng, học giống hệt nhau → dùng khởi tạo ngẫu nhiên nhỏ (Xavier cho tanh/sigmoid, He cho ReLU).</p>
</div>

<!-- =========================== TRANG 2 =========================== -->
<div class="page" id="p2">
<h1>TỜ 2/8 — MLP: tham số, lan truyền thuận/ngược, đồ thị tính toán <small>(M02, M03-B2, M04, M05-B3)</small></h1>


<h2>6. Kiến trúc &amp; kích thước</h2>
<div class="f">
<div>Tầng l: n_in → n_out: <b>W⁽ˡ⁾ ∈ ℝ^(n_out×n_in), b⁽ˡ⁾ ∈ ℝ^(n_out)</b></div>
<div>Số tham số tầng = n_out·n_in + n_out = n_out(n_in + 1)</div>
<div>VD 3→4(ReLU)→3(softmax): 4·3+4 + 3·4+3 = 12+4+12+3 = <b>31</b></div>
<div>VD 3→4(ReLU)→1(sigmoid): W⁽¹⁾ 4×3, b⁽¹⁾ 4×1, W⁽²⁾ 1×4, b⁽²⁾ 1×1 → 21 tham số</div>
</div>
<p>Ký hiệu “3→4(ReLU)→1”: 3 đặc trưng vào, tầng ẩn 4 neuron ReLU, 1 đầu ra. Ba bài toán (hồi quy / nhị phân / đa lớp) chỉ khác <b>tầng ra + loss</b> (mục 2).</p>

<h2>7. Lan truyền thuận (forward)</h2>
<div class="f">
<div>z⁽¹⁾ = W⁽¹⁾x + b⁽¹⁾ ,  a⁽¹⁾ = f(z⁽¹⁾)  (f = ReLU)</div>
<div>z⁽²⁾ = W⁽²⁾a⁽¹⁾ + b⁽²⁾ ,  ŷ = g(z⁽²⁾)  (g = identity / σ / softmax)</div>
<div>Phần tử: zᵢ = Σⱼ Wᵢⱼ xⱼ + bᵢ  (hàng i của W nhân với x)</div>
</div>
<p class="small"><b>Mẹo nhân ma trận tay:</b> viết từng hàng: “Hàng 1: 0.5·1.2 + (−0.3)(−0.7) + 0.2·0.3 + 0.1 = 0.97”. Cẩn thận dấu khi nhân hai số âm. Bag-of-embeddings (M04): x = trung bình các vector embedding của câu, rồi vào MLP như thường.</p>

<h2>8. Lan truyền ngược (backprop) — tổng quát</h2>
<div class="f">
<div>① δ⁽ᴸ⁾ = ∂L/∂z⁽ᴸ⁾ (bảng mục 3)</div>
<div>② <b>∂L/∂W⁽ˡ⁾ = δ⁽ˡ⁾ · (a⁽ˡ⁻¹⁾)ᵀ</b>   (a⁽⁰⁾ = x)  → cùng kích thước W⁽ˡ⁾</div>
<div>③ <b>∂L/∂b⁽ˡ⁾ = δ⁽ˡ⁾</b></div>
<div>④ <b>δ⁽ˡ⁻¹⁾ = [(W⁽ˡ⁾)ᵀ δ⁽ˡ⁾] ⊙ f′(z⁽ˡ⁻¹⁾)</b>   (⊙ = nhân từng phần tử)</div>
<div>⑤ W ← W − η·∂L/∂W ; b ← b − η·∂L/∂b  (dùng W CŨ ở bước ④)</div>
</div>
<p><b>Chain rule 1 trọng số</b> (để giải thích):<br>
<span class="m">∂L/∂w₁₁⁽¹⁾ = (∂L/∂ŷ)(∂ŷ/∂a₁)(∂a₁/∂z₁)(∂z₁/∂w₁₁) = (ŷ−y)·w₁⁽²⁾·f′(z₁)·x₁</span></p>
<p><b>Ngoại tích</b> δ·aᵀ: phần tử (i,j) = δᵢ·aⱼ. VD δ=[−0.5;0], x=[1;2] → [[−0.5, −1],[0, 0]].</p>
<div class="warn">Neuron có z ≤ 0 (ReLU) ⇒ f′=0 ⇒ δ=0 ⇒ <b>không truyền gradient</b>: cả hàng của ∂L/∂W⁽¹⁾ và phần tử ∂L/∂b⁽¹⁾ tương ứng = 0, tham số đó không đổi.</div>

<h2>9. Ví dụ đầy đủ: MLP hồi quy 1 bước (M02-C2)</h2>
<div class="ex">
x=[1;2], y=2, W⁽¹⁾=[[1,0],[−1,1]], b⁽¹⁾=[0;−2], W⁽²⁾=[0.5,−1], b⁽²⁾=0.5, L=½(ŷ−y)², η=0.1<br>
<b>Fwd:</b> z⁽¹⁾=[1;−1] → a⁽¹⁾=[1;0] → ŷ=z⁽²⁾=0.5·1−1·0+0.5=1 → L=0.5<br>
<b>Out:</b> δ⁽²⁾=ŷ−y=−1 → ∂W⁽²⁾=δ⁽²⁾a⁽¹⁾ᵀ=[−1,0], ∂b⁽²⁾=−1<br>
<b>Ẩn:</b> W⁽²⁾ᵀδ⁽²⁾=[−0.5;1], ReLU′=[1;0] → δ⁽¹⁾=[−0.5;0] → ∂W⁽¹⁾=[[−0.5,−1],[0,0]], ∂b⁽¹⁾=[−0.5;0]<br>
<b>Update:</b> W⁽¹⁾=[[1.05,0.1],[−1,1]], b⁽¹⁾=[0.05;−2], W⁽²⁾=[0.6,−1], b⁽²⁾=0.6<br>
<b>Kiểm tra:</b> z⁽¹⁾=[1.3;−1], a=[1.3;0], ŷ=1.38, L=0.1922 &lt; 0.5 ✓
</div>

<h2>10. Ví dụ: MLP phân lớp softmax (M02-C3)</h2>
<div class="ex">
a⁽¹⁾=[1;1], z⁽²⁾=[1;0;1] → D = e¹+e⁰+e¹ = 2e+1 = 6.4366 → ŷ=[0.4223;0.1554;0.4223] (Σ=1)<br>
Nhãn lớp 2: L = −ln 0.1554 = ln 6.4366 = <b>1.8620</b><br>
δ⁽²⁾ = ŷ−y = [0.4223; −0.8446; 0.4223] → ∂W⁽²⁾ = δ⁽²⁾a⁽¹⁾ᵀ (3×2, mỗi hàng 2 phần tử bằng nhau), ∂b⁽²⁾ = δ⁽²⁾
</div>

<h2>11. Ví dụ: MLP nhị phân (M03-B2, M04-B1)</h2>
<div class="ex">
M03: h=ReLU(z⁽¹⁾)=[0.97;0;0;0], z⁽²⁾=0.6·0.97+0.15=0.732, ŷ=σ(0.732)=0.6752 ≥ 0.5 → lớp 1.<br>
M04: x=(e(w₁)+e(w₂))/2=[0.5;1.5], a₁=[1;2.5], h=[1;2.5], a₂=2·1−1·2.5−1=−1.5, ŷ=σ(−1.5)=0.1824 → nhãn 0; y=0: BCE=−ln(1−0.1824)=0.2014.
</div>

<h2>12. Vì sao cần hàm kích hoạt phi tuyến (M05-B3)</h2>
<p>Bỏ ReLU: h = z ⇒ ŷ = W⁽²⁾(W⁽¹⁾x+b⁽¹⁾)+b⁽²⁾ = (W⁽²⁾W⁽¹⁾)x + (W⁽²⁾b⁽¹⁾+b⁽²⁾) — vẫn là hàm affine. <b>Hợp các phép affine là affine</b> ⇒ nhiều tầng tuyến tính ≡ 1 tầng. VD M05: ŷ = 2(x₁+x₂−2)+3(2x₁−x₂)+0.5 = 8x₁ − x₂ − 3.5. ReLU đưa vào tính phi tuyến để biểu diễn quan hệ phức tạp.</p>
<div class="ex">M05-B3: x=[1,2]: z=[1;0] → h=[1;0] (ReLU(0)=0) → ŷ=2·1+3·0+0.5=2.5. Loss: MSE (MAE/Huber nếu ngoại lai).</div>

<h2>13. Đa nhiệm &amp; pipeline (M05-B1, B2)</h2>
<ul>
<li><b>2 đầu ra chung đầu vào</b>: ŷ = wᵀx+b (identity, MSE) và p = σ(w_cᵀx+b_c) (BCE); L = L_MSE + λL_BCE. VD ŷ=2·2+3·1+1=8; z_c=−1 → p=0.2689 → c=0.</li>
<li><b>Ưu</b>: chia sẻ biểu diễn, 2 nhiệm vụ cùng lúc, mỗi đầu loss riêng. <b>Hạn chế</b>: nhiệm vụ có thể xung đột gradient; phải chọn λ; nếu đầu ra tuyến tính thì không biểu diễn quan hệ phi tuyến.</li>
<li><b>Phát hiện bất thường</b>: xₜ → hồi quy ŷₜ → phần dư rₜ=|yₜ−ŷₜ| → logistic p(a=1|rₜ) → so ngưỡng. VD ŷ=0.5+0.3·3=2.9, r=1.1, z=2·1.1−1=1.2, p=0.7685 &gt; 0.7 → cảnh báo. Chỉ cảnh báo <b>sau khi</b> đo được yₜ.</li>
<li><b>Chống rò rỉ dữ liệu (chuỗi thời gian)</b>: chia theo thời gian (train trước, val/test sau), không xáo trộn; fit chuẩn hóa/khối hồi quy chỉ trên train; không dùng thông tin tương lai/nhãn test để chọn tham số.</li>
</ul>

<h2>14. Backprop mẫu: sigmoid + BCE (M03-B2, giả sử y=1)</h2>
<div class="f">
<div>δ⁽²⁾ = ŷ − y (vô hướng) ;  ∂W⁽²⁾ = δ⁽²⁾hᵀ (1×4) ;  ∂b⁽²⁾ = δ⁽²⁾</div>
<div>δ⁽¹⁾ = W⁽²⁾ᵀδ⁽²⁾ ⊙ 1[z⁽¹⁾&gt;0] (4×1) ;  ∂W⁽¹⁾ = δ⁽¹⁾xᵀ (4×3)</div>
</div>
<div class="ex">ŷ=0.67524, y=1: L=−ln 0.67524=0.3927; δ⁽²⁾=−0.32476 · h=[0.97;0;0;0] → ∂W⁽²⁾=[−0.3150,0,0,0], ∂b⁽²⁾=−0.3248 · W⁽²⁾=[0.6,−0.4,0.2,0.5], mask=[1,0,0,0] → δ⁽¹⁾=[−0.1949;0;0;0] · x=[1.2;−0.7;0.3] → hàng 1 của ∂W⁽¹⁾=[−0.2338, 0.1364, −0.0585], các hàng khác 0; ∂b⁽¹⁾=[−0.1949;0;0;0].</div>

<h2>G. Đồ thị tính toán (computation graph)</h2>
<ul class="small">
<li><b>Nút biến</b> (hộp): đầu vào x, tham số W, b, và mọi kết quả trung gian; <b>nút phép toán</b> (tròn): ×, +, flatten, ReLU, softmax…</li>
<li>Mũi tên theo chiều tính <b>xuôi</b>; ghi <b>kích thước</b> cạnh mỗi biến; tham số (W, b) là lá đi vào phép toán.</li>
<li>Mỗi dòng công thức = 1 nút phép toán + 1 nút kết quả.</li>
</ul>
<div class="ex"><b>Đề 3.2</b> (n = flatten(x), m = W⁽¹⁾n + b⁽¹⁾, h = ReLU(m), z = W⁽²⁾h + b⁽²⁾, y = softmax(z); H = số neuron ẩn):<svg viewBox="0 0 260 172" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Cambria, serif"><defs><marker id="ah" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="#333"/></marker></defs><rect x="4.0" y="26" width="36" height="16" rx="2" fill="#dbe7f5" stroke="#1f3a5f" stroke-width="0.7"/><text x="22" y="37.5" text-anchor="middle" font-size="9" font-style="italic">x</text><text x="22" y="50" text-anchor="middle" font-size="6.5" fill="#444">10×10</text><line x1="40" y1="34" x2="58" y2="34" stroke="#333" stroke-width="0.7" marker-end="url(#ah)"/><ellipse cx="80" cy="34" rx="21.0" ry="8" fill="#fff3d6" stroke="#b07800" stroke-width="0.7"/><text x="80" y="37" text-anchor="middle" font-size="7.5">flatten</text><line x1="101" y1="34" x2="117" y2="34" stroke="#333" stroke-width="0.7" marker-end="url(#ah)"/><rect x="117.0" y="26" width="36" height="16" rx="2" fill="#dbe7f5" stroke="#1f3a5f" stroke-width="0.7"/><text x="135" y="37.5" text-anchor="middle" font-size="9" font-style="italic">n</text><text x="135" y="50" text-anchor="middle" font-size="6.5" fill="#444">100×1</text><line x1="153" y1="34" x2="183" y2="34" stroke="#333" stroke-width="0.7" marker-end="url(#ah)"/><circle cx="192" cy="34" r="8" fill="#fff3d6" stroke="#b07800" stroke-width="0.7"/><text x="192" y="37.5" text-anchor="middle" font-size="10">×</text><rect x="172.0" y="2" width="40" height="16" rx="2" fill="#dbe7f5" stroke="#1f3a5f" stroke-width="0.7"/><text x="192" y="13.5" text-anchor="middle" font-size="9" font-style="italic">W⁽¹⁾</text><line x1="192" y1="18" x2="192" y2="26" stroke="#333" stroke-width="0.7" marker-end="url(#ah)"/><text x="226" y="13" font-size="6.5" fill="#444">H×100</text><path d="M192,42 L192,64 L22,64 L22,84" fill="none" stroke="#333" stroke-width="0.7" marker-end="url(#ah)"/><circle cx="22" cy="92" r="8" fill="#fff3d6" stroke="#b07800" stroke-width="0.7"/><text x="22" y="95.5" text-anchor="middle" font-size="10">+</text><rect x="37.0" y="60" width="30" height="16" rx="2" fill="#dbe7f5" stroke="#1f3a5f" stroke-width="0.7"/><text x="52" y="71.5" text-anchor="middle" font-size="9" font-style="italic">b⁽¹⁾</text><text x="70" y="71.5" text-anchor="start" font-size="6.5" fill="#444">H×1</text><path d="M52,76 L52,82 L28,87" fill="none" stroke="#333" stroke-width="0.7" marker-end="url(#ah)"/><line x1="30" y1="92" x2="66" y2="92" stroke="#333" stroke-width="0.7" marker-end="url(#ah)"/><rect x="66.0" y="84" width="36" height="16" rx="2" fill="#dbe7f5" stroke="#1f3a5f" stroke-width="0.7"/><text x="84" y="95.5" text-anchor="middle" font-size="9" font-style="italic">m</text><text x="84" y="108" text-anchor="middle" font-size="6.5" fill="#444">H×1</text><line x1="102" y1="92" x2="116" y2="92" stroke="#333" stroke-width="0.7" marker-end="url(#ah)"/><ellipse cx="134" cy="92" rx="17.0" ry="8" fill="#fff3d6" stroke="#b07800" stroke-width="0.7"/><text x="134" y="95" text-anchor="middle" font-size="7.5">ReLU</text><line x1="151" y1="92" x2="165" y2="92" stroke="#333" stroke-width="0.7" marker-end="url(#ah)"/><rect x="165.0" y="84" width="36" height="16" rx="2" fill="#dbe7f5" stroke="#1f3a5f" stroke-width="0.7"/><text x="183" y="95.5" text-anchor="middle" font-size="9" font-style="italic">h</text><text x="183" y="108" text-anchor="middle" font-size="6.5" fill="#444">H×1</text><line x1="201" y1="92" x2="222" y2="92" stroke="#333" stroke-width="0.7" marker-end="url(#ah)"/><circle cx="231" cy="92" r="8" fill="#fff3d6" stroke="#b07800" stroke-width="0.7"/><text x="231" y="95.5" text-anchor="middle" font-size="10">×</text><rect x="211.0" y="60" width="40" height="16" rx="2" fill="#dbe7f5" stroke="#1f3a5f" stroke-width="0.7"/><text x="231" y="71.5" text-anchor="middle" font-size="9" font-style="italic">W⁽²⁾</text><line x1="231" y1="76" x2="231" y2="84" stroke="#333" stroke-width="0.7" marker-end="url(#ah)"/><text x="216" y="110" font-size="6.5" fill="#444">10×H</text><path d="M231,100 L231,122 L22,122 L22,142" fill="none" stroke="#333" stroke-width="0.7" marker-end="url(#ah)"/><circle cx="22" cy="150" r="8" fill="#fff3d6" stroke="#b07800" stroke-width="0.7"/><text x="22" y="153.5" text-anchor="middle" font-size="10">+</text><rect x="37.0" y="118" width="30" height="16" rx="2" fill="#dbe7f5" stroke="#1f3a5f" stroke-width="0.7"/><text x="52" y="129.5" text-anchor="middle" font-size="9" font-style="italic">b⁽²⁾</text><text x="70" y="129.5" text-anchor="start" font-size="6.5" fill="#444">10×1</text><path d="M52,134 L52,140 L28,145" fill="none" stroke="#333" stroke-width="0.7" marker-end="url(#ah)"/><line x1="30" y1="150" x2="66" y2="150" stroke="#333" stroke-width="0.7" marker-end="url(#ah)"/><rect x="66.0" y="142" width="36" height="16" rx="2" fill="#dbe7f5" stroke="#1f3a5f" stroke-width="0.7"/><text x="84" y="153.5" text-anchor="middle" font-size="9" font-style="italic">z</text><text x="84" y="166" text-anchor="middle" font-size="6.5" fill="#444">10×1</text><line x1="102" y1="150" x2="118" y2="150" stroke="#333" stroke-width="0.7" marker-end="url(#ah)"/><ellipse cx="144" cy="150" rx="25.0" ry="8" fill="#fff3d6" stroke="#b07800" stroke-width="0.7"/><text x="144" y="153" text-anchor="middle" font-size="7.5">softmax</text><line x1="169" y1="150" x2="187" y2="150" stroke="#333" stroke-width="0.7" marker-end="url(#ah)"/><rect x="187.0" y="142" width="36" height="16" rx="2" fill="#dbe7f5" stroke="#1f3a5f" stroke-width="0.7"/><text x="205" y="153.5" text-anchor="middle" font-size="9" font-style="italic">y</text><text x="205" y="166" text-anchor="middle" font-size="6.5" fill="#444">10×1 (Σ=1)</text></svg>
<span class="small">Đề in nhầm y = softmax(x): đúng là softmax(z). Số tham số = 100H + H + 10H + 10.</span></div>
<div class="f">
<div><b>Lan truyền ngược trên đồ thị</b>: đi ngược từ L, tại mỗi nút:</div>
<div>gradient vào = gradient từ trên (upstream) × đạo hàm cục bộ (local)</div>
<div>Nút có nhiều nhánh ra ⇒ <b>cộng</b> các gradient lại</div>
<div><b>+</b>: chia đều gradient cho mọi đầu vào · <b>×</b> (a·b): ∂/∂a = upstream·b, ∂/∂b = upstream·a (“đổi chéo”) · <b>max</b>: chỉ nhánh lớn nhất nhận gradient</div>
</div>
<div class="ex"><b>VD</b> f = (x + y)·z, x=−2, y=5, z=−4: q = x+y = 3, f = q·z = −12. Ngược: ∂f/∂f = 1 → ∂f/∂z = q = 3, ∂f/∂q = z = −4 → ∂f/∂x = ∂f/∂y = −4·1 = −4.</div>

<h2>15. Embedding, Dropout, BatchNorm</h2>
<ul>
<li><b>Embedding</b> E ∈ ℝ^(V×d): e(w) = hàng của E = one-hotᵀ·E. Số tham số = V·d. Bag-of-embeddings: x = (1/T)Σ e(wₜ).</li>
<li><b>Dropout</b> (p): lúc train tắt ngẫu nhiên neuron với xác suất p, nhân phần còn lại với 1/(1−p) (inverted dropout); lúc test giữ nguyên ⇒ chống overfitting.</li>
<li><b>BatchNorm</b>: x̂ = (x−μ_B)/√(σ²_B+ε), y = γx̂+β ⇒ ổn định, train nhanh hơn, cho phép η lớn hơn.</li>
<li><b>Early stopping</b>: dừng khi loss validation không giảm sau k epoch.</li>
</ul>

<h2>16. Kiểm tra nhanh kích thước</h2>
<table>
<tr><th>Đại lượng</th><th>Kích thước</th></tr>
<tr><td>x (1 mẫu)</td><td>n₀×1</td></tr>
<tr><td>W⁽ˡ⁾ · ∂L/∂W⁽ˡ⁾</td><td>nₗ×nₗ₋₁</td></tr>
<tr><td>b⁽ˡ⁾, z⁽ˡ⁾, a⁽ˡ⁾, δ⁽ˡ⁾</td><td>nₗ×1</td></tr>
<tr><td>Batch X (B mẫu, dạng hàng)</td><td>B×n₀ → Z = XWᵀ + bᵀ</td></tr>
<tr><td>Softmax ŷ, one-hot y</td><td>K×1</td></tr>
</table>
</div>

<!-- =========================== TRANG 3 =========================== -->
<div class="page" id="p3">
<h1>TỜ 3/8 — (CUỐI KỲ) CNN, RNN, LSTM, (GRU), Seq2Seq <small>(M03-B2C2, M04, M05-B4…B6)</small></h1>
<h2>C. CNN — kích thước, tham số, tính tay</h2>
<div class="f">
<div><b>O = ⌊(N + 2P − K)/S⌋ + 1</b>  (N: cạnh vào, K: kernel, P: padding, S: stride)</div>
<div>“valid”: P=0 · “same” (S=1): P=(K−1)/2 ⇒ O=N</div>
<div>Bộ lọc có độ sâu = C_in ; <b>độ sâu output = số bộ lọc</b></div>
<div><b>Tham số Conv</b> = (K·K·C_in + 1)·C_out ;  Dense = (n_in + 1)·n_out</div>
<div>Pool F×F (mặc định S=F): O = ⌊(N − F)/S⌋ + 1 ; ReLU/Pool/Flatten: 0 tham số</div>
<div>Flatten H×W×C → H·W·C</div>
</div>
<p class="small"><b>Tích chập tay</b>: trượt kernel, mỗi vị trí = Σ(phần tử ⊙ kernel). Convolution thật lật kernel 180° (kernel đối xứng thì như nhau); framework DL dùng cross-correlation (không lật). <b>Max-pool</b>: lấy max mỗi ô F×F; avg-pool: trung bình.</p>
<div class="ex"><b>Đề 4.1</b> 128×128×3, 32 lọc 3×3, S=2, P=1: O=⌊(128+2−3)/2⌋+1=64 → 64×64×32; lọc 3×3×3; tham số (27+1)·32=896.<br>
<b>Đề 4.2</b> X 4×4, K=[[0,−¼,0],[−¼,1,−¼],[0,−¼,0]] (= tâm − ¼·4 láng giềng): (0,0): 7−(6+1+3+8)/4=2.5; (0,1): 3−(3+7+4+4)/4=−1.5; (1,0): 8−(7+5+4+7)/4=2.25; (1,1): 4−(3+8+4+4)/4=−0.75 → max-pool 2×2 = <b>2.5</b>.</div>
<table>
<tr><th>Đề 5.1 Lớp</th><th>Output</th><th>Tham số</th></tr>
<tr><td>Input</td><td>28×28×1</td><td>0</td></tr>
<tr><td>Conv2D 64, 3×3, valid</td><td>26×26×64</td><td>(9+1)·64=640</td></tr>
<tr><td>ReLU</td><td>26×26×64</td><td>0</td></tr>
<tr><td>MaxPool 2×2</td><td>13×13×64</td><td>0</td></tr>
<tr><td>Flatten</td><td>10816</td><td>0</td></tr>
<tr><td>Dense 128</td><td>128</td><td>10816·128+128=1 384 576</td></tr>
<tr><td>Dense 10 (softmax)</td><td>10</td><td>128·10+10=1 290</td></tr>
</table>
<p class="small"><b>Vì sao CNN</b>: kết nối cục bộ + chia sẻ trọng số ⇒ ít tham số hơn Dense rất nhiều; pooling giảm kích thước, bất biến dịch chuyển nhỏ; học đặc trưng phân cấp (cạnh → hình → vật). Transfer learning: dùng lại mạng đã huấn luyện, fine-tune tầng cuối.</p>

<h2>14. RNN (vanilla, Elman)</h2>
<div class="f">
<div><b>hₜ = tanh(W_x xₜ + W_h hₜ₋₁ + b_h)</b> ,  h₀ = 0</div>
<p class="small"><b>Đề 5.2 (ký hiệu U, V, W)</b>: sₜ = tanh(U·xₜ + W·sₜ₋₁ + b), oₜ = softmax(V·sₜ + c), s₀ = 0; U, V, W dùng chung mọi t.</p>
<div>Many-to-one: <b>ŷ = σ(W_y h_T + b_y)</b> (nhị phân) · softmax (nhiều lớp) · identity (hồi quy)</div>
<div>Many-to-many: ŷₜ = g(W_y hₜ + b_y) tại mọi bước</div>
</div>
<table>
<tr><th>Tham số</th><th>Kích thước</th><th>VD D=2,H=3,O=1</th></tr>
<tr><td>W_x (W_xh)</td><td>H × D</td><td>3×2</td></tr>
<tr><td>W_h (W_hh)</td><td>H × H</td><td>3×3</td></tr>
<tr><td>b_h</td><td>H</td><td>3×1</td></tr>
<tr><td>W_y</td><td>O × H</td><td>1×3</td></tr>
<tr><td>b_y</td><td>O</td><td>1×1</td></tr>
</table>
<p class="small">Tổng = HD + H² + H + OH + O (VD: 6+9+3+3+1 = 22). <b>Tham số dùng chung cho mọi bước t</b> ⇒ số tham số không phụ thuộc độ dài chuỗi.</p>
<p><b>Bảng làm bài:</b> t | W_x xₜ | W_h hₜ₋₁ | aₜ = tổng + b_h | hₜ = tanh(aₜ). Giữ 4–5 chữ số thập phân ở các bước trung gian, làm tròn ở cuối.</p>
<div class="warn"><b>One-hot:</b> nếu xₜ là one-hot vị trí k thì W_x xₜ = <b>cột k</b> của W_x (không cần nhân). VD V=[i, love, sports, books, movies], “love” → cột 2.</div>
<div class="ex"><b>M04 (i love sports)</b>, H=2: a₁=[0.2;0.7] → h₁=[0.197;0.604]; a₂=[0.199;0.983] → h₂=[0.196;0.754]; a₃=[0.269;1.143] → h₃=[0.263;0.815]; z=0.5·0.263−0.4·0.815+0.1=−0.095 → ŷ=0.476 → lớp 0.<br>
<b>M04-B2</b>: a₁=[1;1] → h₁=[0.7616;0.7616]; a₂=[2.7616;1.7616] → h₂=[0.9920;0.9427]; a=0.9347 → ŷ=0.7180 → nhãn 1; BCE(y=1)=−ln 0.718=0.3313. Hồi quy trên h₂: ŝ=−0.5·0.992+0.9427=0.4467, MSE với s=0.4: 0.0022.<br>
<b>M05-B4</b>: x=(1,0): a₁=[0.5;−0.5] → h₁=[0.4621;−0.4621]; a₂=W_h h₁=[0.2311;−0.2311] → h₂=[0.2270;−0.2270]; z=0.254 → p=0.5632 → c=1.<br>
<b>M03</b> 4 bước, H=3: h₄=[−0.3523;0.6213;0.0750], z=−0.2030 → ŷ=0.4494 → lớp 0.</div>
<p><b>Vai trò h_T</b>: vector tóm tắt (encoding) cả chuỗi, được cập nhật qua từng token nên chứa thông tin h₁…h_{T−1} và x_T; many-to-one chỉ đưa h_T vào lớp phân loại.</p>

<h2>15. BPTT, vanishing / exploding gradient</h2>
<div class="f">
<div>∂L/∂hₖ = ∂L/∂h_T · ∏_{t=k+1}^{T} ∂hₜ/∂hₜ₋₁ ,  ∂hₜ/∂hₜ₋₁ = diag(1 − hₜ²)·W_h</div>
<div>Tích nhiều thừa số &lt;1 ⇒ <b>triệt tiêu</b> (khó nhớ xa); &gt;1 ⇒ <b>bùng nổ</b></div>
<div>∂L/∂W_h = Σₜ δₜ hₜ₋₁ᵀ (cộng dồn qua mọi bước vì dùng chung W_h)</div>
</div>
<p class="small">Khắc phục: LSTM/GRU (đường cộng tính qua cₜ), gradient clipping (bùng nổ), khởi tạo tốt, truncated BPTT, attention.</p>

<h2>16. LSTM</h2>
<div class="f">
<div>fₜ = σ(W_f[hₜ₋₁; xₜ] + b_f)  — cổng quên</div>
<div>iₜ = σ(W_i[hₜ₋₁; xₜ] + b_i)  — cổng vào</div>
<div>gₜ = tanh(W_g[hₜ₋₁; xₜ] + b_g) — ứng viên (c̃ₜ)</div>
<div>oₜ = σ(W_o[hₜ₋₁; xₜ] + b_o)  — cổng ra</div>
<div><b>cₜ = fₜ ⊙ cₜ₋₁ + iₜ ⊙ gₜ</b>   <b>hₜ = oₜ ⊙ tanh(cₜ)</b></div>
<div>Số tham số = 4·[H(D+H) + H]</div>
</div>
<ul class="small">
<li><b>cₜ</b> = trạng thái ô (bộ nhớ dài hạn, cập nhật <b>cộng tính</b>); <b>hₜ</b> = trạng thái ẩn (đầu ra lộ ra cho tầng sau).</li>
<li><b>Cổng quên</b> quyết định giữ bao nhiêu cₜ₋₁: f≈1 nhớ lâu, f≈0 xóa. Đường cộng ⇒ gradient qua nhiều bước ít bị triệt tiêu (∂cₜ/∂cₜ₋₁ = fₜ).</li>
</ul>
<div class="ex"><b>M05-B5</b> (f=i=o=0.5, g=tanh(0.5)=0.4621 mỗi bước): c₁=0.5·0+0.5·0.4621=0.2311, h₁=0.5·tanh(0.2311)=0.1135; c₂=0.5·0.2311+0.2311=0.3466, h₂=0.5·tanh(0.3466)=0.1667; ŷ=1+2·0.1667=1.3333; logit=5·0.1667−1=−0.1667 → p=0.4584 → không cảnh báo.</div>

<h2>17. GRU (tham khảo)</h2>
<div class="f">
<div>zₜ = σ(W_z[hₜ₋₁;xₜ]) ,  rₜ = σ(W_r[hₜ₋₁;xₜ])</div>
<div>h̃ₜ = tanh(W[rₜ⊙hₜ₋₁; xₜ]) ,  hₜ = (1−zₜ)⊙hₜ₋₁ + zₜ⊙h̃ₜ</div>
<div>Số tham số = 3·[H(D+H) + H] (ít hơn LSTM, không có cₜ)</div>
</div>

<h2>18. Seq2Seq (encoder–decoder)</h2>
<div class="f">
<div>Encoder: hₜ = tanh(W_x xₜ + W_h hₜ₋₁) ;  <b>c = h_T</b> (vector ngữ cảnh)</div>
<div>Decoder: sₜ = tanh(f(sₜ₋₁, e(yₜ₋₁), c)) ;  zₜ = W_o sₜ + b_o ;  <b>pₜ = softmax(zₜ)</b></div>
<div>Greedy: ŷₜ = argmax pₜ ;  dừng khi sinh &lt;eos&gt; hoặc đạt độ dài tối đa</div>
<div>Loss = Σₜ −ln pₜ(yₜ*) (cross-entropy theo từng token, cộng qua các bước)</div>
</div>
<ul class="small">
<li><b>Huấn luyện:</b> teacher forcing — đưa token <i>đúng</i> của bước trước vào decoder. <b>Suy luận:</b> tự hồi quy — đưa token mô hình vừa sinh.</li>
<li><b>Hạn chế:</b> nén cả câu nguồn vào 1 vector c cố định (nút thắt thông tin) ⇒ câu dài mất chi tiết ⇒ dùng <b>Attention</b>: αₜᵢ = softmax(score(sₜ₋₁,hᵢ)), cₜ = Σᵢ αₜᵢhᵢ (mỗi bước nhìn lại mọi hᵢ).</li>
</ul>
<div class="ex"><b>M05-B6</b> “turn left”: h₁=tanh(0.5)=0.4621, h₂=tanh(0.25+0.2311)=0.4471=c. s₁=tanh(0.5·0.4471)=0.2199 → z₁=[0.4398;−0.2199;0;−1] → p₁=[0.4170;0.2156;0.2686;0.0988] → “tournez”. e₁=1: s₂=tanh(0.2236+0.5)=0.6191 → z₂=[−1.7618;1.3809;0;−1] → p₂=[0.0311;0.7210;0.1812;0.0667] → “gauche”.</div>

<h2>19. RNN vs MLP bag-of-embeddings</h2>
<p>Trung bình embedding <b>làm mất thứ tự từ</b>: “dog bites man” và “man bites dog” cho cùng x. RNN xử lý tuần tự, giữ ngữ cảnh trong hₜ ⇒ phân biệt được; tín hiệu ở bước đầu (VD “hoàn tiền”) vẫn ảnh hưởng tới h_T. Hạn chế RNN: phụ thuộc dài (vanishing), xử lý tuần tự khó song song.</p>

<h2>20. Các kiểu RNN</h2>
<table>
<tr><th>Kiểu</th><th>Ví dụ</th></tr>
<tr><td>one-to-one</td><td>MLP thường</td></tr>
<tr><td>one-to-many</td><td>sinh chú thích ảnh</td></tr>
<tr><td>many-to-one</td><td>phân loại cảm xúc, spam (M04)</td></tr>
<tr><td>many-to-many (đồng bộ)</td><td>gán nhãn từ loại, NER</td></tr>
<tr><td>many-to-many (seq2seq)</td><td>dịch máy (M05-B6)</td></tr>
</table>
<p class="small"><b>Bidirectional</b>: hₜ = [→hₜ ; ←hₜ] (kích thước 2H), dùng ngữ cảnh 2 phía, không dùng cho sinh văn bản tự hồi quy. <b>Stacked RNN</b>: hₜ của tầng dưới là xₜ của tầng trên.</p>

<h2>21. Attention tính tay</h2>
<div class="f">
<div>Điểm: eᵢ = sᵀhᵢ (dot) · hoặc vᵀtanh(W₁s+W₂hᵢ) (additive)</div>
<div>αᵢ = softmax(e)ᵢ = exp(eᵢ)/Σⱼexp(eⱼ) ;  c = Σᵢ αᵢhᵢ</div>
<div>Self-attention: Attention(Q,K,V) = softmax(QKᵀ/√d_k)·V</div>
</div>
<div class="ex">VD h₁=[1;0], h₂=[0;1], s=[2;0]: e=(2,0) → α=(e²/(e²+1), 1/(e²+1))=(0.8808, 0.1192) → c=[0.8808; 0.1192].</div>

<h2>22. Mô hình ngôn ngữ (LM)</h2>
<div class="f">
<div>P(w₁…w_T) = ∏ₜ P(wₜ | w₁…wₜ₋₁)</div>
<div>Bigram (MLE): P(w | v) = count(v,w) / count(v)  · Laplace: (count(v,w)+1)/(count(v)+V)</div>
<div>RNN-LM: pₜ = softmax(W_y hₜ + b) dự đoán token kế tiếp; L = −(1/T)Σ ln pₜ(wₜ₊₁)</div>
<div><b>Perplexity</b> = exp(L) = (∏ pₜ)^(−1/T) (càng nhỏ càng tốt)</div>
</div>
<div class="ex">VD p = 0.5, 0.25: L = (0.693+1.386)/2 = 1.0397 → PPL = e^1.0397 = 2.828 (=√8).</div>
</div>

<!-- =========================== TRANG 4 =========================== -->
<div class="page" id="p4">
<h1>TỜ 4/8 — Bảng tra số, lý thuyết, checklist, CRISP-DM, ma trận nhầm lẫn <small>(σ′ = σ(1−σ); σ(−x)=1−σ(x); tanh(−x)=−tanh x)</small></h1>

<h2>20. Bảng tra eˣ, σ, tanh (x ≥ 0)</h2>
__VALUE_TABLE__
__EXTRA_TABLE__
<p class="small">Nội suy tuyến tính giữa 2 dòng: f(x) ≈ f(a) + (x−a)/(0.1)·[f(a+0.1) − f(a)]. Giá trị âm: σ(−0.095) = 1 − σ(0.095) ≈ 0.476.</p>

<h2>21. Bảng −ln p (dùng cho BCE/CE)</h2>
__LN_TABLE__
<p class="small">Hàng = phần mười, cột = phần trăm. VD −ln 0.72 → hàng 0.7, cột +.02 = 0.329. ln(ab)=ln a+ln b; −ln(1−p) tra tại 1−p. ln 2=0.6931, ln 3=1.0986, ln 10=2.3026, e=2.71828.</p>

<h2>22. Mẫu trả lời lý thuyết / nhận xét</h2>
<ul>
<li><b>Gradient sigmoid nhỏ hơn tuyến tính?</b> Chain rule thêm thừa số σ′(z)=ŷ(1−ŷ) ≤ 0.25 ⇒ mỗi số hạng bị nhân ≤ 0.25 (M01: −5.17 vs −22.67). Khi ŷ→0 hoặc 1: σ′→0 (bão hòa) ⇒ gradient triệt tiêu, học chậm.</li>
<li><b>Trường hợp nào hội tụ nhanh hơn?</b> Tuyến tính (MSE 27.67→21.87 so với 22.92→22.60 sau 1 bước; tuyến tính hội tụ về w=2, b=1, MSE→0).</li>
<li><b>Dữ liệu có hợp sigmoid?</b> Không nếu y ∉ (0,1); sigmoid hợp với xác suất/nhãn 0–1 (phân loại nhị phân).</li>
<li><b>Chọn MSE hay BCE cho phân loại?</b> BCE: δ = ŷ−y không có σ′ nên không bị bão hòa; MSE+sigmoid học chậm khi sai nhiều.</li>
<li><b>Tại sao ReLU ở tầng ẩn?</b> Tính toán rẻ, gradient = 1 khi z&gt;0 (giảm vanishing), tạo thưa. Nhược: “dying ReLU” (z≤0 mãi ⇒ không học) → Leaky ReLU.</li>
<li><b>Tầng ra hồi quy dùng identity</b> vì y không bị chặn; sigmoid làm méo/giới hạn dự báo và bão hòa.</li>
<li><b>Learning rate η</b>: quá lớn → dao động/phân kỳ; quá nhỏ → hội tụ chậm.</li>
<li><b>Overfitting</b> (train tốt, val kém): thêm dữ liệu, regularization L2/dropout, early stopping, giảm độ phức tạp. Underfitting: tăng mô hình, train lâu hơn.</li>
<li><b>Chỉ số hồi quy</b>: MAE (cùng đơn vị, dễ hiểu, ít bị ngoại lai), RMSE (cùng đơn vị, phạt nặng sai số lớn), R² (tỉ lệ phương sai giải thích được).</li>
<li><b>Chỉ số phân loại</b>: Acc=(TP+TN)/N; Precision=TP/(TP+FP); Recall=TP/(TP+FN); F1=2PR/(P+R). Dữ liệu lệch lớp → dùng P/R/F1 thay Accuracy.</li>
<li><b>Vì sao chọn RNN/LSTM</b> cho chuỗi: xét thứ tự &amp; ngữ cảnh, tham số dùng chung, chuỗi dài tùy ý. LSTM hơn RNN: nhớ xa nhờ cₜ và cổng quên.</li>
<li><b>Ngưỡng quyết định</b>: p ≥ 0.5 → 1 (hoặc ngưỡng đề cho, VD 0.7). Hạ ngưỡng ↑ recall, ↓ precision.</li>
</ul>

<h2>23. Checklist trước khi nộp</h2>
<ul class="small">
<li>☐ Kích thước ∂L/∂W = kích thước W? ∂L/∂b = kích thước b?</li>
<li>☐ Dùng đúng e = ŷ − y; dấu của gradient; update là <b>trừ</b> η·g.</li>
<li>☐ Loss có ½ / chia N / hệ số 2 khớp đề? (M01: 2/N; M02: ½; M03: e²)</li>
<li>☐ ReLU′ = 0 với z ≤ 0 → hàng tương ứng = 0.</li>
<li>☐ Softmax: Σŷ = 1? CE chỉ lấy lớp đúng.</li>
<li>☐ RNN: h₀ = 0, cộng b_h ở mọi bước, dùng hₜ₋₁ mới nhất.</li>
<li>☐ Tính lại forward sau update → loss giảm (nếu đề hỏi).</li>
<li>☐ Ghi đơn vị/nhãn kết luận rõ ràng (lớp 0/1, có cảnh báo hay không).</li>
</ul>

<h2>24. Thêm mẫu trả lời</h2>
<ul class="small">
<li><b>Train/val/test</b>: train để học, validation để chọn siêu tham số/early stopping, test chỉ đánh giá 1 lần cuối. Dữ liệu thời gian → chia theo thời gian.</li>
<li><b>Ma trận nhầm lẫn</b>: hàng = thực tế, cột = dự đoán; TP (1→1), FN (1→0), FP (0→1), TN (0→0).</li>
<li><b>Vanishing gradient</b>: sigmoid/tanh bão hòa, chuỗi dài, mạng sâu → dùng ReLU, LSTM/GRU, BatchNorm, residual, khởi tạo tốt. <b>Exploding</b> → gradient clipping.</li>
<li><b>Seq2Seq + attention</b>: mỗi bước giải mã có ngữ cảnh cₜ riêng ⇒ không còn nút thắt, căn chỉnh được từ nguồn ↔ đích.</li>
</ul>
<div class="warn"><b>Lỗi đã gặp trong bài M (đừng lặp lại):</b> M02-d ghi b⁽¹⁾_mới=[0.05; 2] — đúng là [0.05; <b>−2</b>]; M03-A5 ghi ∂L/∂b = 9.64 — đúng là <b>−9.64</b> (cập nhật vẫn đúng). Luôn chép dấu cẩn thận.</div>

<h2>Q. CRISP-DM &amp; ma trận nhầm lẫn</h2>
<table>
<tr><th>#</th><th>Bước</th><th>Vai trò</th></tr>
<tr><td>1</td><td>Business Understanding</td><td>xác định mục tiêu kinh doanh → mục tiêu ML, tiêu chí thành công</td></tr>
<tr><td>2</td><td><b>Data Understanding</b></td><td>thu thập, mô tả, khám phá (EDA), kiểm tra chất lượng (thiếu, nhiễu, ngoại lai)</td></tr>
<tr><td>3</td><td><b>Data Preparation</b></td><td>làm sạch, chọn/biến đổi đặc trưng, mã hóa, chuẩn hóa, tạo tập train/test (tốn thời gian nhất)</td></tr>
<tr><td>4</td><td>Modeling</td><td>chọn thuật toán, huấn luyện, tinh chỉnh siêu tham số (có thể quay lại 3)</td></tr>
<tr><td>5</td><td>Evaluation</td><td>đánh giá theo mục tiêu kinh doanh, quyết định triển khai hay lặp lại</td></tr>
<tr><td>6</td><td>Deployment</td><td>đưa vào sử dụng, giám sát, bảo trì, báo cáo</td></tr>
</table>
<p class="small">Mũi tên 2 chiều: 1 ↔ 2 và 3 ↔ 4. Vòng ngoài: quy trình lặp lại.</p>
<p><b>Cách lập ma trận nhầm lẫn</b>: xét từng cặp (y_gt, y_pred): (1,1)=TP, (0,0)=TN, (0,1)=FP, (1,0)=FN; đếm → điền bảng hàng = thực tế, cột = dự đoán; kiểm tra tổng = N.</p>
<div class="ex"><b>Đề 1.2</b> (15 mẫu): TP=6, FN=3, FP=4, TN=2. Acc=(6+2)/15=0.533; P=6/10=0.6; R=6/9=0.667; F1=2·0.6·0.667/1.267=0.632.
<table><tr><th></th><th>Dự đoán 1</th><th>Dự đoán 0</th></tr><tr><th>Thực tế 1</th><td>TP 6</td><td>FN 3</td></tr><tr><th>Thực tế 0</th><td>FP 4</td><td>TN 2</td></tr></table></div>
</div>
<!-- =========================== TRANG 5 =========================== -->
<div class="page big" id="p5">
<h1>TỜ 5/8 — Nền tảng ML: định nghĩa, dữ liệu, quy trình, đánh giá <small>(chương 01–04 · DL01, DL02b, DL03a, DL04a)</small></h1>

<h2>A. Học máy là gì</h2>
<div class="f">
<div><b>Mitchell:</b> chương trình học nếu hiệu năng <b>P</b> trên tác vụ <b>T</b> tăng nhờ kinh nghiệm <b>E</b></div>
<div>VD spam: T = phân loại email · P = % đúng · E = email đã gán nhãn</div>
<div>Lập trình truyền thống: Data + Program → Output · ML: Data + Output → Program</div>
<div>Mọi thuật toán ML = <b>Biểu diễn</b> + <b>Tối ưu</b> + <b>Đánh giá</b></div>
</div>
<table>
<tr><th>Loại học</th><th>Dữ liệu</th><th>Ví dụ</th></tr>
<tr><td>Có giám sát</td><td>(x, y)</td><td>hồi quy giá nhà; phân lớp lành/ác</td></tr>
<tr><td>Không giám sát</td><td>chỉ x</td><td>phân cụm, PCA, tách nguồn âm</td></tr>
<tr><td>Bán giám sát</td><td>ít nhãn</td><td>gán nhãn giả</td></tr>
<tr><td>Tăng cường</td><td>s, a, r</td><td>robot, game → học policy s→a</td></tr>
</table>
<p class="small"><b>Dùng ML khi:</b> không có chuyên gia (sao Hỏa); chuyên gia không giải thích được (giọng nói, chữ viết); cần cá nhân hóa; dữ liệu khổng lồ. <b>Không dùng</b> khi đã có công thức (tính lương). <b>i.i.d.:</b> train/test cùng phân phối; khác phân phối → transfer learning.</p>
<p class="small"><b>Lịch sử:</b> 1943 McCulloch–Pitts · 1958 Perceptron (Rosenblatt) · 1969 Minsky–Papert: XOR → mùa đông AI · 1982 Hopfield · 1986 backprop, RNN · 1989–98 LeCun CNN · 2010s deep learning (dữ liệu lớn + GPU).</p>

<h2>B. Quy trình huấn luyện &amp; chọn mô hình</h2>
<ol class="small">
<li>Cất <b>test 20%</b> (không đụng tới).</li>
<li>Tách <b>validation 20%</b> từ phần còn lại.</li>
<li>Train nhiều cấu hình (grid / random search siêu tham số).</li>
<li>Chọn cấu hình tốt nhất trên validation.</li>
<li>Train lại trên train + validation.</li>
<li>Đo test <b>một lần</b> → báo cáo.</li>
</ol>
<div class="f">
<div>h* = argmin<sub>h∈H</sub> EmpLoss(h) + λ·Complexity(h)</div>
<div>EmpLoss = (1/N)Σ L(y, h(x)) · L1 = |y−ŷ| · L2 = (y−ŷ)² · 0/1 loss</div>
</div>
<table>
<tr><th></th><th>Lỗi train</th><th>Lỗi val/test</th><th>Xử lý</th></tr>
<tr><td>Underfit (bias cao)</td><td>cao</td><td>cao</td><td>mô hình lớn hơn, thêm đặc trưng, train lâu</td></tr>
<tr><td>Overfit (variance cao)</td><td>thấp</td><td>cao</td><td>thêm dữ liệu, regularization, đơn giản hóa, early stopping</td></tr>
<tr><td>Vừa đủ</td><td>thấp</td><td>thấp</td><td>—</td></tr>
</table>
<ul class="small">
<li><b>Occam's Razor:</b> lỗi tương đương → chọn mô hình đơn giản hơn.</li>
<li><b>Baseline yếu:</b> luôn đoán lớp phổ biến nhất (66% ham → 68% chưa phải tốt). <b>Mạnh:</b> kết quả đã công bố.</li>
<li><b>Learning curve:</b> thêm dữ liệu → accuracy tăng rồi bão hòa; không vượt được <b>Bayes error</b>.</li>
<li><b>k-fold CV:</b> chia k phần, mỗi phần làm test một lần, lấy trung bình; <b>stratified</b> giữ tỉ lệ lớp; LOOCV: k = N.</li>
<li><b>Rò rỉ dữ liệu:</b> fit chuẩn hóa / điền khuyết trên toàn bộ dữ liệu; dùng test để chọn siêu tham số; chuỗi thời gian mà xáo trộn.</li>
</ul>

<h2>C. Thang đo thuộc tính</h2>
<table>
<tr><th>Thang</th><th>Phép toán</th><th>Thống kê</th><th>Ví dụ</th></tr>
<tr><td>Nominal</td><td>= ≠</td><td>mode, entropy, χ²</td><td>màu mắt, mã SV</td></tr>
<tr><td>Ordinal</td><td>+ &lt; &gt;</td><td>median, percentile</td><td>A/B/C, cao/thấp</td></tr>
<tr><td>Interval</td><td>+ + −</td><td>mean, std, Pearson</td><td>°C, ngày</td></tr>
<tr><td>Ratio</td><td>+ × ÷</td><td>trung bình nhân, %</td><td>Kelvin, tuổi, tiền</td></tr>
</table>
<p class="small">Rời rạc (đếm được, nhị phân) vs liên tục. Kiểu tập dữ liệu: <b>record</b> (bảng, document, transaction) · <b>graph</b> · <b>ordered</b> (chuỗi, chuỗi thời gian, gen).</p>

<h2>D. Chất lượng dữ liệu &amp; tiền xử lý</h2>
<table>
<tr><th>Vấn đề</th><th>Xử lý</th></tr>
<tr><td>Nhiễu</td><td>lọc, thu thập lại</td></tr>
<tr><td>Ngoại lai</td><td>IQR (ngoài [Q1 − 1.5·IQR, Q3 + 1.5·IQR]), z-score &gt; 3; xóa / coi như thiếu</td></tr>
<tr><td>Thiếu</td><td>xóa dòng / cột; <b>imputation</b> mean, median, mode, kNN, iterative</td></tr>
<tr><td>Trùng lặp</td><td>khử trùng (dedup)</td></tr>
</table>
<div class="f">
<div><b>z-score:</b> x′ = (x − x̄)/s · <b>min–max:</b> x′ = (x − min)/(max − min) ∈ [0,1]</div>
<div>VD x = [2, 4, 6] → x̄ = 4, s = 2 → z = [−1, 0, 1]</div>
</div>
<ul class="small">
<li><b>Aggregation</b> (ngày → tháng), <b>sampling</b> (có/không hoàn lại, phân tầng).</li>
<li><b>Curse of dimensionality:</b> số chiều ↑ → mật độ → 0, mọi điểm gần như cách đều → khoảng cách mất nghĩa.</li>
<li><b>Giảm chiều:</b> PCA (chiếu lên hướng có phương sai lớn nhất: vector riêng ma trận hiệp phương sai / SVD), ISOMAP, t-SNE (trực quan), autoencoder.</li>
<li><b>Chọn đặc trưng:</b> embedded (cây, L1) · filter (bỏ cột tương quan cao) · wrapper (thử tập con với mô hình) · brute-force.</li>
<li><b>Tạo đặc trưng:</b> BMI = cân nặng/chiều cao², x₁x₂, x², ln x; Fourier; rời rạc hóa; <b>one-hot</b> cho biến định danh.</li>
</ul>

<h2>E. Khoảng cách &amp; tương đồng</h2>
<div class="f">
<div><b>Minkowski:</b> d = (Σ|pₖ − qₖ|ʳ)^(1/r) · r = 1 Manhattan · r = 2 Euclid · r = ∞ max|pₖ − qₖ|</div>
<div><b>Cosine</b> = A·B / (‖A‖‖B‖) (chỉ xét hướng — hợp văn bản)</div>
<div><b>SMC</b> = (f₁₁ + f₀₀)/tổng · <b>Jaccard</b> = f₁₁/(f₀₁ + f₁₀ + f₁₁) (bỏ cặp 0-0)</div>
<div><b>Pearson</b> r = cov(p,q)/(sd_p·sd_q) ∈ [−1, 1] (chỉ quan hệ tuyến tính)</div>
</div>
<div class="ex">A = (2,1), B = (4,3), C = (1,1): Euclid d(A,C) = 1, d(A,B) = 2.828 · Manhattan 1 và 4 · cos(A,C) = 3/√10 = 0.949 · cos(A,B) = 11/11.18 = 0.984.<br>
p = 1000000000, q = 0000001001: f₀₁ = 2, f₁₀ = 1, f₀₀ = 7, f₁₁ = 0 → SMC = 0.7 · Jaccard = 0.</div>
<p class="small"><b>Metric:</b> d ≥ 0 và d = 0 ⇔ p = q · đối xứng · bất đẳng thức tam giác. Phải <b>chuẩn hóa</b> trước khi tính khoảng cách nếu các thuộc tính khác thang. <b>Thống kê:</b> mean (nhạy ngoại lai) · <b>median</b>, <b>IQR = Q3 − Q1</b> (bền) · mode · range · variance.</p>

<h2>F. Đánh giá nâng cao</h2>
<div class="f">
<div>TPR = Recall = TP/(TP+FN) · FPR = FP/(FP+TN) · Specificity = TN/(TN+FP)</div>
<div>F1 = 2TP/(2TP + FP + FN) · Kappa = (acc − acc_ngẫu_nhiên)/(1 − acc_ngẫu_nhiên)</div>
<div>Cost = Σ C(i|j)·n(i|j) · <b>CI 95%:</b> acc ± 1.96·√(acc(1−acc)/n)</div>
</div>
<div class="ex">M1: TP 150, FN 40, FP 60, TN 250 → Acc 0.80 · P 0.714 · R 0.789 · F1 0.75. Ma trận chi phí C(+|+) = −1, C(−|+) = 100, C(+|−) = 1, C(−|−) = 0 → Cost = −150 + 4000 + 60 = <b>3910</b>.<br>
acc = 0.8, n = 100 → 0.8 ± 0.078 = <b>[0.722; 0.878]</b>.</div>
<ul class="small">
<li><b>ROC:</b> trục tung TPR, trục hoành FPR, vẽ khi đổi ngưỡng; (0,0) = luôn âm, (1,1) = luôn dương, (0,1) lý tưởng; đường chéo = ngẫu nhiên.</li>
<li><b>AUC</b> = 1 hoàn hảo, 0.5 ngẫu nhiên. Hai đường ROC cắt nhau → mỗi mô hình tốt ở một vùng FPR.</li>
<li><b>Mất cân bằng lớp</b> (9990 âm / 10 dương): luôn đoán âm vẫn đạt 99.9% → dùng P, R, F1, AUC, cost.</li>
<li>Lỗi loại I (theo slide, H₀ = "thật là Yes"): bác bỏ khi đúng → FN; lỗi loại II → FP.</li>
</ul>
</div>

<!-- =========================== TRANG 6 =========================== -->
<div class="page big" id="p6">
<h1>TỜ 6/8 — Hồi quy, logistic, đồ thị tính toán, perceptron, MLP chi tiết <small>(chương 05–08 · DL05, DL06a, DLCoBan Ch01, Ch03)</small></h1>

<h2>G. Hồi quy tuyến tính (bình phương tối thiểu)</h2>
<div class="f">
<div><b>a = Σ(xᵢ − x̄)(yᵢ − ȳ) / Σ(xᵢ − x̄)²</b> · <b>b = ȳ − a·x̄</b></div>
<div>Dạng ma trận: <b>w = (XᵀX)⁻¹Xᵀy</b> (X có cột 1 cho bias; (XᵀX)⁻¹Xᵀ = giả nghịch đảo)</div>
<div>Cách tìm: R(a,b) = Σ(axᵢ + b − yᵢ)² → ∂R/∂a = 0, ∂R/∂b = 0 → hệ 2 phương trình</div>
<div>r = Σ(x−x̄)(y−ȳ) / √(Σ(x−x̄)²·Σ(y−ȳ)²)</div>
</div>
<div class="ex">(1,3), (2,5), (3,7): x̄ = 2, ȳ = 5 → a = (2 + 0 + 2)/(1 + 0 + 1) = <b>2</b>, b = 5 − 4 = <b>1</b> → y = 2x + 1.</div>
<p class="small"><b>Vì sao vẫn dùng GD:</b> nghịch đảo XᵀX (d × d) tốn O(d³); d = 10 000 là không khả thi; XᵀX có thể suy biến (đa cộng tuyến, d &gt; N). <b>Đường quyết định</b> w·x = b: w·x &gt; b → lớp 1 (góc giữa w và x &lt; 90°).</p>

<h2>H. Hồi quy logistic &amp; BCE</h2>
<div class="f">
<div>y ~ Bernoulli: p(y|x) = ŷʸ(1 − ŷ)¹⁻ʸ, ŷ = σ(wᵀx)</div>
<div>max log-likelihood ⇔ min <b>BCE</b> = −y ln ŷ − (1 − y) ln(1 − ŷ) ⇔ min KL(p_data‖p_model)</div>
<div><b>∇w L = (ŷ − y)·x</b> (không có nghiệm đóng → lặp GD)</div>
<div>∂L/∂ŷ = (ŷ − y)/(ŷ(1 − ŷ)) · ×σ′ = ŷ(1 − ŷ) ⇒ ∂L/∂z = ŷ − y</div>
</div>
<div class="ex">x = 2, y = 1, w₀ = 0, w₁ = 0.5, η = 0.1: u = 1 → ŷ = 0.7311 → L = 0.3133 · ∂u = −0.2689 → ∂w₀ = −0.2689, ∂w₁ = −0.5379 → w₀ = 0.0269, w₁ = 0.5538.</div>

<h2>I. Đồ thị tính toán (DL06a)</h2>
<ul class="small">
<li>3 loại nút: <b>Input</b> (x, y) · <b>Parameter</b> (w, b) · <b>Compute</b> (phép toán).</li>
<li><b>Forward</b> tính &amp; lưu giá trị; <b>backward</b> tính gradient từ L.grad = 1, đi ngược thứ tự.</li>
<li>Mỗi nút chỉ cần biết đạo hàm cục bộ theo đối số của nó (tính mô-đun) → framework autograd.</li>
<li><b>Fan-out &gt; 1: cộng dồn</b>: d/dy L(u(y), v(y)) = ∂L/∂u·u′ + ∂L/∂v·v′.</li>
<li>Gradient cả tập = Σ gradient từng mẫu (một lượt fw/bw mỗi mẫu).</li>
</ul>
<pre class="small">x.grad = y.grad = u.grad = v.grad = 0; L.grad = 1
u.grad += L.grad·∂L/∂u ;  v.grad += L.grad·∂L/∂v
y.grad += u.grad·∂u/∂y ;  y.grad += v.grad·∂v/∂y
x.grad += y.grad·∂y/∂x</pre>
<div class="ex">y = x², L = 2y, x = 3: L = 18 · ∂L/∂y = 2 · ∂L/∂x = 2·2x = <b>12</b> (= 4x ✓).<br>Logistic: u = w₀ + w₁x → ŷ = σ(u) → L = BCE · ∂L/∂w₀ = ∂L/∂u · ∂L/∂w₁ = ∂L/∂u·x.</div>

<h2>J. Perceptron: luật học &amp; dạng "kích hoạt khi nào"</h2>
<div class="f">
<div>a = Σwᵢxᵢ + b → output = step(a) · bias ≠ 0 để đường biên không bắt buộc qua gốc O</div>
<div><b>Chỉ khi sai:</b> w ← w + η·t·x ; b ← b + η·t (t ∈ {−1, +1})</div>
<div>Định lý: dữ liệu <b>tách được tuyến tính</b> → hội tụ sau hữu hạn bước; không tách được → lặp mãi</div>
</div>
<table>
<tr><th>AND</th><th>x</th><th>t</th><th>s</th><th>đoán</th><th>cập nhật</th></tr>
<tr><td>a</td><td>(0,0)</td><td>−1</td><td>0</td><td>+1 ✗</td><td>b = −1</td></tr>
<tr><td>b</td><td>(0,1)</td><td>−1</td><td>−1</td><td>−1 ✓</td><td>—</td></tr>
<tr><td>c</td><td>(1,0)</td><td>−1</td><td>−1</td><td>−1 ✓</td><td>—</td></tr>
<tr><td>d</td><td>(1,1)</td><td>+1</td><td>−1</td><td>−1 ✗</td><td>w = (1,1), b = 0</td></tr>
</table>
<p class="small">w₀ = (0,0), b₀ = 0, η = 1, step(0) = +1 → hội tụ sau <b>6 epoch</b>: <b>w = (2, 1), b = −3</b> (đường 2x₁ + x₂ = 3).</p>
<div class="warn"><b>Dạng "mạng kích hoạt khi nào"</b> (DLCoBan 1.3): (1) viết điều kiện nơ-ron ra = 1 theo các o_ẩn · (2) liệt kê tổ hợp {0,1} thỏa · (3) mỗi nơ-ron ẩn → bất phương trình theo x₁, x₂ · (4) lấy giao, vẽ miền.</div>
<div class="ex">n₁ = step(x₁ + x₂ − 1.5), n₂ = step(x₁ + x₂ − 0.5), o = step(−2n₁ + n₂ − 0.5) → o = 1 ⇔ n₁ = 0, n₂ = 1 ⇔ <b>0.5 ≤ x₁ + x₂ &lt; 1.5</b> (dải giữa 2 đường) = XOR trên {0,1}.<br>
"SV xuất sắc": 0.4·BTL + 0.6·CK ≥ 9 → w = [0.4, 0.6], bias −9, thêm 0 ≤ điểm ≤ 10.</div>
<p class="small">1 perceptron = 1 đường thẳng. Tầng ẩn tạo nhiều nửa mặt phẳng, tầng ra ghép bằng AND/OR/NOT → miền lồi, miền rời, xấp xỉ hình tròn.</p>

<h2>K. MLP: kích hoạt, vector hóa, một bước huấn luyện</h2>
<table>
<tr><th>Hàm</th><th>Ưu</th><th>Nhược</th></tr>
<tr><td>Sigmoid</td><td>(0,1), xác suất</td><td>σ′ ≤ 0.25 → vanishing; <b>không zero-centered</b> → gradient các w cùng dấu, cập nhật zig-zag</td></tr>
<tr><td>tanh = 2σ(2x) − 1</td><td>zero-centered (−1,1)</td><td>vẫn vanishing</td></tr>
<tr><td>ReLU</td><td>không bão hòa x &gt; 0, nhanh</td><td><b>dying ReLU</b> (z ≤ 0 mãi → không học)</td></tr>
<tr><td>Leaky / PReLU max(αx, x)</td><td>sửa dying ReLU</td><td>thêm α (PReLU học α)</td></tr>
</table>
<div class="f">
<div>Batch m mẫu: Z = WᵀX + b · A = σ(Z) · dZ = A − Y</div>
<div>dW = (1/m)·X·dZᵀ · db = (1/m)·ΣdZ · W ← W − α·dW</div>
<div>Tầng ẩn: ∂J/∂wᵢⱼ⁽ˡ⁾ = eⱼ⁽ˡ⁾·aᵢ⁽ˡ⁻¹⁾ · ∂J/∂b⁽ˡ⁾ = e⁽ˡ⁾</div>
</div>
<div class="ex">DLCoBan 3.6.1 (1 nơ-ron sigmoid, CE): w₁ = w₂ = w_b = 0.25, x = (0.1, 0.2), bias = 1, y = 1, η = 0.1 → z = 0.325 · ŷ = 0.5805 · L = 0.5438 · δ = −0.4195 → ∂w₁ = −0.04195, ∂w₂ = −0.0839, ∂w_b = −0.4195 → w₁ = 0.2542, w₂ = 0.2584, w_b = 0.2919.</div>
<p class="small"><b>Vì sao ma trận + GPU:</b> forward cả batch = nhân ma trận, song song hóa được; vì vậy mỗi tầng dùng chung một hàm kích hoạt. <b>Khởi tạo:</b> không để toàn 0 (đối xứng); Xavier cho tanh/sigmoid, He cho ReLU. <b>Vì sao cần phi tuyến:</b> W₂(W₁x + b₁) + b₂ = (W₂W₁)x + … vẫn là affine.</p>

<h2>S. Đề cũ — đáp án nhanh</h2>
<table>
<tr><th>Câu</th><th>Đáp án</th></tr>
<tr><td>1.1</td><td>(a) Data Understanding · (b) Data Preparation (vai trò: mục 35)</td></tr>
<tr><td>1.2</td><td>TP 6, FN 3, FP 4, TN 2 → Acc 8/15 = 0.533; P 0.6; R 0.667; F1 0.632</td></tr>
<tr><td>2.1</td><td>y = τ(−2.5x₁ + x₂ + 3) (lớp +1 phía trên; thử (0,0) ↦ s = 3 ≥ 0)</td></tr>
<tr><td>2.2</td><td>s = −0.5x₁ + x₂ + 0.5; biên qua (1,0), (0,−0.5); a, b, c → +1 (sai), d → +1 (đúng); J = 2.0</td></tr>
<tr><td>3.1</td><td>Đọc trọng số trên hình; mạng XOR: n₁ ≈ AND, n₂ ≈ OR → x = (1,1) cho 0</td></tr>
<tr><td>3.2</td><td>x 10×10 → n 100 → W⁽¹⁾ H×100, b⁽¹⁾ H → m, h H → W⁽²⁾ 10×H, b⁽²⁾ 10 → z, y 10 (đề in nhầm softmax(x))</td></tr>
<tr><td>4.1</td><td>O = ⌊(128 + 2 − 3)/2⌋ + 1 = 64 → 64×64×32; lọc 3×3×3; 896 tham số</td></tr>
<tr><td>4.2</td><td>Conv → [[2.5, −1.5], [2.25, −0.75]] → max-pool = 2.5</td></tr>
<tr><td>5.1</td><td>26×26×64 (640) → ReLU → 13×13×64 → 10816 → 128 (1 384 576) → 10 (1 290); tổng 1 386 506</td></tr>
<tr><td>5.2</td><td>sₜ = tanh(Uxₜ + Wsₜ₋₁ + b), oₜ = softmax(Vsₜ + c), s₀ = 0, U/V/W dùng chung</td></tr>
</table>
</div>

<!-- =========================== TRANG 7 =========================== -->
<div class="page big" id="p7">
<h1>TỜ 7/8 — Huấn luyện tốt (Regularization, Optimization) &amp; CNN chi tiết <small>(chương 09–10 · DL09a, DL09b, DLCoBan Ch05)</small></h1>

<h2>L. Regularization (↑ bias một chút, ↓ variance)</h2>
<div class="f">
<div>L̃ = L + αR(w) (chỉ áp lên trọng số, không áp lên bias)</div>
<div><b>L2:</b> R = ½‖w‖² ⇒ <b>w ← (1 − ηα)w − η∇L</b> (weight decay; ≡ MAP với prior Gauss)</div>
<div><b>L1:</b> R = ‖w‖₁ ⇒ nghiệm <b>thưa</b> (nhiều w = 0) → tự chọn đặc trưng</div>
<div>Nghiệm L2: w̃ = (H + αI)⁻¹Hw* → thành phần theo trị riêng λᵢ bị nhân λᵢ/(λᵢ + α)</div>
</div>
<div class="ex">L2: w = 1, η = 0.1, α = 0.01, ∇L = 0.5 → w = 0.999 − 0.05 = <b>0.949</b>.<br>
x = (1,2,1): w₁ = (0, 0.75, 0) và w₂ = (0.25, 0.5, 0.25) cùng output. L2: 0.5625 vs 0.375 → chọn <b>w₂</b> (dàn đều). L1: 0.75 vs 1 → chọn <b>w₁</b> (thưa).</div>
<ul class="small">
<li><b>Early stopping:</b> dừng khi lỗi validation tăng, lấy trọng số tốt nhất; rẻ nhất, phổ biến nhất; dưới một số giả định tương đương L2.</li>
<li><b>Ensemble:</b> E[(1/K Σεₖ)²] = <b>v/K + (K−1)c/K</b> → lỗi không tương quan (c = 0) thì giảm còn v/K; tương quan hoàn toàn thì không lợi gì. Các kiểu: khác khởi tạo · khác mô hình · <b>bagging</b> (bootstrap).</li>
<li><b>Dropout μ ≈ 0.5:</b> tắt ngẫu nhiên nơ-ron = ensemble 2ᴹ mạng con dùng chung trọng số; chống co-adaptation. Mô hình tuyến tính: E_z[f(x,z)] = ½f(x) → <b>khi test nhân trọng số với (1 − μ)</b> (hoặc inverted dropout lúc train).</li>
<li><b>Data augmentation:</b> crop, lật, affine, blur, nhiễu, cutout, màu, thời tiết. <b>Giữ nguyên nhãn</b>: lật "d" → "b", xoay "6" → "9" là sai. So sánh 2 mạng phải dùng cùng augmentation.</li>
</ul>

<h2>M. Optimization</h2>
<ul class="small">
<li><b>Khó khăn:</b> loss không lồi (nhiều cực tiểu, phần lớn tốt) · vách dốc → <b>gradient clipping</b> · điểm yên ngựa · vùng phẳng (sigmoid bão hòa, dead ReLU) · thung lũng hẹp (SGD zig-zag).</li>
<li>η nhỏ → chậm; η lớn → dao động / phân kỳ.</li>
</ul>
<div class="f">
<div><b>Mini-batch SGD:</b> w ← w − η·(1/B)Σ∇L_b · iteration = 1 lần cập nhật · epoch = N/B iteration</div>
<div><b>Robbins–Monro:</b> hội tụ nếu Σηₜ = ∞ và Ση²ₜ &lt; ∞ (VD ηₜ = η/t)</div>
<div><b>Momentum:</b> m ← β₁m + (1−β₁)g ; w ← w − ηm (β₁ = 0.9)</div>
<div><b>Nesterov:</b> tính g tại điểm nhìn trước ŵ = w − ηβ₁m</div>
<div><b>RMSprop:</b> v ← β₂v + (1−β₂)g² ; w ← w − η·g/(√v + ε) (β₂ = 0.999, ε = 10⁻⁸)</div>
<div><b>Adam:</b> m, v như trên · m̂ = m/(1−β₁ᵗ), v̂ = v/(1−β₂ᵗ) · w ← w − η·m̂/(√v̂ + ε)</div>
<div><b>LR schedule:</b> η/t · ηαᵗ · step decay (×0.5 mỗi K epoch)</div>
</div>
<div class="ex">Momentum với g = 1 liên tục: m = 0.1 → 0.19 → 0.271 (lệch về 0 lúc đầu → cần hiệu chỉnh bias).<br>
Adam bước 1, g = 0.5, η = 0.1: m = 0.05, v = 0.00025 → m̂ = 0.5, v̂ = 0.25 → bước = <b>0.1 = η·sign(g)</b>.</div>
<ul class="small">
<li><b>Bậc 2</b> (Newton, L-BFGS): Hessian quá lớn, nhiễu với mini-batch → không dùng cho DL.</li>
<li><b>BatchNorm:</b> x̂ = (x − μ_B)/√(σ²_B + ε), y = γx̂ + β; khi test dùng trung bình tích lũy lúc train.</li>
<li><b>ResNet:</b> học phần dư (skip connection) → mạng rất sâu vẫn học được. <b>Xavier/He</b> init. Pretrain → fine-tune; self-supervision; curriculum learning.</li>
</ul>
<table>
<tr><th>Đường cong học</th><th>Chẩn đoán → xử lý</th></tr>
<tr><td>train, val đều cao, phẳng</td><td>underfit → mô hình lớn hơn</td></tr>
<tr><td>cả hai còn giảm</td><td>chưa hội tụ → train thêm</td></tr>
<tr><td>train ↓, val ↑</td><td>overfit → early stop, dropout, L2, aug</td></tr>
<tr><td>val dao động mạnh</td><td>tập val quá nhỏ</td></tr>
<tr><td>loss = NaN</td><td>η lớn / log 0 / chia 0 → giảm η, thêm ε</td></tr>
</table>
<p class="small"><b>Gỡ lỗi:</b> overfit 1 → 10 mẫu (≈ 100%) rồi tăng dần · mỗi lần đổi 1 thứ · kiểm tra input/nhãn đúng cặp, xáo trộn · thống kê chuẩn hóa chỉ từ train · nhớ <code>model.train()/eval()</code>, <code>zero_grad()</code> · không softmax trước <code>CrossEntropyLoss</code>.</p>

<h2>N. CNN chi tiết</h2>
<ul class="small">
<li><b>Vì sao CNN:</b> ảnh 224×224×3 = 150 528 đầu vào → FC 1000 nơ-ron ≈ 150 triệu w. CNN dùng <b>kết nối cục bộ</b> + <b>chia sẻ trọng số</b> → ít tham số, bắt đặc trưng ẩn tốt.</li>
<li><b>Lịch sử:</b> Hubel &amp; Wiesel (simple / complex cell) → Neocognitron (Fukushima 1980: S-cell, C-cell) → LeCun 1989 → GPU.</li>
<li><b>Bộ lọc = mẫu cần tìm:</b> giá trị tích chập lớn nhất khi vùng ảnh khớp hoàn toàn bộ lọc → feature map. Lặp conv+pool → đặc trưng trừu tượng dần (cạnh → bộ phận → vật).</li>
<li><b>Pooling:</b> max (khử nhiễu tốt nhất) / average / sum; giảm kích thước, bất biến dịch nhỏ.</li>
<li><b>Tầng FC cuối bắt buộc</b> để có loss và lan truyền ngược học bộ lọc.</li>
</ul>
<div class="f">
<div>S(i,j) = ΣₘΣₙ I(m,n)·K(i−m, j−n) · O = ⌊(N + 2P − K)/S⌋ + 1</div>
<div>Tham số conv = (K·K·C_in + 1)·C_out — <b>không phụ thuộc kích thước ảnh</b></div>
</div>
<table class="num">
<tr><th>Vào</th><th>K</th><th>P</th><th>S</th><th>Lọc</th><th>Ra</th><th>Tham số</th></tr>
<tr><td>10×10×1</td><td>4</td><td>0</td><td>1</td><td>4</td><td>7×7×4</td><td>68</td></tr>
<tr><td>32×32×3</td><td>5</td><td>2</td><td>1</td><td>10</td><td>32×32×10</td><td>760</td></tr>
<tr><td>128×128×3</td><td>3</td><td>1</td><td>2</td><td>32</td><td>64×64×32</td><td>896</td></tr>
<tr><td>28×28×1</td><td>3</td><td>0</td><td>1</td><td>64</td><td>26×26×64</td><td>640</td></tr>
<tr><td>any×any×3</td><td>3</td><td>–</td><td>–</td><td>10</td><td>–</td><td>280</td></tr>
</table>
<table class="num">
<tr><th>LeNet-5</th><th>Output</th><th>Tham số</th></tr>
<tr><td>Input</td><td>32×32×1</td><td>0</td></tr>
<tr><td>Conv 5×5 ×6</td><td>28×28×6</td><td>156</td></tr>
<tr><td>Pool 2×2</td><td>14×14×6</td><td>0</td></tr>
<tr><td>Conv 5×5 ×16</td><td>10×10×16</td><td>2 416</td></tr>
<tr><td>Pool 2×2</td><td>5×5×16 = 400</td><td>0</td></tr>
<tr><td>FC 120</td><td>120</td><td>48 120</td></tr>
<tr><td>FC 84</td><td>84</td><td>10 164</td></tr>
<tr><td>Softmax 10</td><td>10</td><td>850</td></tr>
<tr><td><b>Tổng</b></td><td></td><td><b>61 706</b></td></tr>
</table>
<p class="small"><b>So sánh:</b> ảnh 10×10 → 49 nơ-ron nối đầy đủ cần 4 900 w; 4 bộ lọc 4×4 chỉ cần 64. Ảnh 10×10, kernel 4×4 → 7×7 → max-pool 2×2 → 4×4.</p>
<div class="ex"><b>CNN cho văn bản (Kim 2014):</b> câu s từ × d chiều = ma trận s×d · bộ lọc h×d (h = 2, 3, 4 ↔ bi-, tri-, 4-gram), 2 bộ lọc mỗi h = 6 bộ lọc · mỗi bộ lọc → vector → <b>1-max pooling</b> → nối 6 số → softmax. Cấu hình bài báo: ReLU, h = 3/4/5 × 100 bộ lọc, dropout 0.5, batch 50, word2vec 300 chiều (CBOW, Google News). Câu dài ngắn khác nhau vẫn ra vector cố định nhờ 1-max.</div>
<p class="small"><b>Transfer learning:</b> giữ backbone đã train trên ImageNet, thay và fine-tune tầng cuối.</p>

<h2>T. Câu hỏi lý thuyết thường gặp</h2>
<ul class="small">
<li><b>Validation để làm gì?</b> Chọn siêu tham số mà không nhìn tập test → test vẫn ước lượng trung thực lỗi tổng quát.</li>
<li><b>k-fold hơn holdout?</b> Mọi mẫu đều được test đúng 1 lần; trung bình k lần → ước lượng ít phương sai.</li>
<li><b>Gian lận thẻ: ưu tiên P hay R?</b> Recall (bỏ sót rất đắt), vẫn giữ Precision chấp nhận được.</li>
<li><b>Vì sao Jaccard cho giỏ hàng?</b> Cặp 0-0 (cùng không mua) không mang thông tin.</li>
<li><b>Vì sao backprop hiệu quả?</b> Lưu và tái dùng giá trị trung gian (quy hoạch động), chi phí ≈ một lượt forward.</li>
<li><b>Perceptron luôn hội tụ?</b> Chỉ khi dữ liệu tách được tuyến tính.</li>
<li><b>Dropout giống ensemble?</b> Mỗi mặt nạ là một mạng con; test ≈ trung bình các mạng con.</li>
<li><b>Adam hơn SGD?</b> Bước học riêng từng trọng số (chia √v) + quán tính (m) + hiệu chỉnh bias.</li>
<li><b>Vì sao không dùng Newton?</b> Hessian (số tham số)² quá lớn, nhiễu với mini-batch.</li>
<li><b>CNN ít tham số vì sao?</b> Kết nối cục bộ + chia sẻ trọng số; số tham số không phụ thuộc kích thước ảnh.</li>
<li><b>One-hot không mang nghĩa vì sao?</b> Mọi cặp vector vuông góc → "mèo–chó" cách như "mèo–xe".</li>
<li><b>TF-IDF của từ có trong mọi văn bản?</b> 0 vì IDF = log 1.</li>
<li><b>"and pair" ngắn không phát hiện lỗi?</b> Cụm ngắn phổ biến nên xác suất vẫn cao; cần đủ ngữ cảnh phía trước.</li>
<li><b>RNN-LM hơn n-gram?</b> Không giới hạn n từ; embedding giúp tổng quát hóa; không cần bảng đếm khổng lồ.</li>
</ul>
</div>

<!-- =========================== TRANG 8 =========================== -->
<div class="page big" id="p8">
<h1>TỜ 8/8 — RNN chi tiết, NLP, mô hình ngôn ngữ, thiết kế mạng <small>(chương 11–15 · DLCoBan Ch04, Ch06, Ch07)</small></h1>

<h2>O. RNN chi tiết</h2>
<ul class="small">
<li><b>Dữ liệu chuỗi:</b> thứ tự mang nghĩa ("thích phở nhưng không thích bún bò" ≠ đảo lại); độ dài bất định; văn bản, chuỗi thời gian, audio, video.</li>
<li><b>MLP tự hồi quy bậc k</b> ŷᵢ = f(xᵢ, yᵢ₋₁…yᵢ₋ₖ): không nhớ quá k bước · nhiều tham số · không chia sẻ trọng số giữa các bước.</li>
</ul>
<table>
<tr><th>Dạng</th><th>Ví dụ</th><th>Loss</th></tr>
<tr><td>one-to-many</td><td>sinh nhạc, sinh câu</td><td>Σ các bước</td></tr>
<tr><td>many-to-one</td><td>cảm xúc, spam</td><td>chỉ bước cuối</td></tr>
<tr><td>many-to-many đối xứng</td><td>từ loại, thêm dấu TV, giá theo ngày</td><td>Σ/trung bình</td></tr>
<tr><td>seq2seq (bất đối xứng)</td><td>dịch máy, giọng nói → văn bản</td><td>Σ CE từng token</td></tr>
</table>
<div class="f">
<div>a₀ = 0 · aᵢ = f(Wₐₓxᵢ + Wₐₐaᵢ₋₁ + bₐ) · ŷᵢ = g(W_yₐaᵢ + b_y) · f = tanh/ReLU, g = softmax/σ</div>
<div>ΔW_yₐ = Σᵢ ∂L/∂lᵢ·∂lᵢ/∂ŷᵢ·g′·aᵢᵀ · ΔWₐₐ dùng Pᵢ = f′·(aᵢ₋₁ + Wₐₐ·Pᵢ₋₁), P₀ = 0</div>
<div>BPTT: gradient = <b>tổng qua mọi bước</b> · ∂aₜ/∂aₜ₋₁ = diag(1 − aₜ²)·Wₐₐ</div>
<div>Tham số RNN = HD + H² + H + OH + O · LSTM = 4[H(D+H) + H] · GRU = 3[…] · BiRNN: 2H chiều</div>
</div>
<div class="ex">aₜ = tanh(0.5xₜ + aₜ₋₁), x = (1,1): a₁ = 0.4621, a₂ = 0.7452 · ∂a₂/∂a₁ = 1 − a₂² = 0.4446 &lt; 1 → nhân qua nhiều bước → <b>vanishing</b>.<br>
"HELLO": one-hot 4 chiều {H,E,L,O}, H = 3 → Wₐₓ 3×4, Wₐₐ 3×3, W_yₐ 4×3; đưa "H","E" → ŷ₂ = [.23 .33 .18 .25] → đoán "E" (sai, cần "L") → cập nhật W_yₐ ← W_yₐ − η(ŷ − y)aᵀ.</div>
<p class="small"><b>Ưu:</b> độ dài tùy ý, kích thước mô hình cố định, dùng thông tin quá khứ, chia sẻ trọng số (giảm overfit). <b>Nhược:</b> tuần tự (khó song song, không tận dụng GPU) · quên xa (vanishing/exploding) → LSTM/GRU, clipping · chỉ nhìn quá khứ → Bi-RNN. RNN không luôn tốt hơn MLP: dữ liệu không có thứ tự thì MLP đủ và nhanh hơn.</p>

<h2>P. NLP</h2>
<ul class="small">
<li><b>Ứng dụng:</b> phân loại văn bản, cảm xúc, NER, topic modeling, dịch máy, chatbot, tóm tắt.</li>
<li><b>Tiền xử lý:</b> làm sạch chuỗi thô → <b>tách từ</b> (TV: hôm_qua, lập_trình) → stemming / lemmatization (ate → eat) → POS → bỏ <b>stop word</b> (và, nhưng, thì…).</li>
<li><b>Biểu diễn tốt:</b> mỗi từ 1 biểu diễn; từ cùng nghĩa → vector gần nhau.</li>
<li><b>One-hot:</b> thưa, số chiều = |V|, mọi cặp từ cosine = 0 (không nghĩa), overfit khi |V| lớn.</li>
</ul>
<div class="f">
<div>TF(t,d) = f(t,d)/max f(u,d) · IDF(t) = log(|D| / số văn bản chứa t) · TF-IDF = TF × IDF</div>
<div>Embedding E ∈ ℝ^{|V|×d}: e(w) = one-hot(w)ᵀE (lấy hàng) · tham số = |V|·d</div>
<div><b>CBOW:</b> ngữ cảnh → từ giữa · <b>Skip-gram:</b> từ giữa → ngữ cảnh (tốt cho từ hiếm)</div>
</div>
<div class="ex">D1 "Hôm_qua tôi học lập_trình", D2 "Hôm_nay tôi cũng học lập_trình", D3 "Ngày_mai tôi không học lập_trình". V = [hôm_qua, hôm_nay, ngày_mai, tôi, cũng, không, học, lập_trình].<br>
BoW: D1 [1,0,0,1,0,0,1,1] · D2 [0,1,0,1,1,0,1,1] · D3 [0,0,1,1,0,1,1,1].<br>
TF-IDF (log₁₀): tôi/học/lập_trình có ở cả 3 → IDF = 0; hôm_qua → log 3 = 0.477 → D1 [0.48,0,…] · D2 [0,0.48,0,0,0.48,0,0,0] · D3 [0,0,0.48,0,0,0.48,0,0]. Hạn chế: mất thứ tự từ.</div>
<p class="small"><b>Kiến trúc:</b> tiền xử lý → <b>Embedding</b> → CNN/RNN/LSTM → tầng ra. TF-IDF + SVM/NB = baseline nhanh · MLP trên trung bình embedding mất thứ tự · CNN bắt n-gram · RNN giữ thứ tự. Auto-encoder: Encoder N×k, Decoder k×N nén one-hot.</p>

<h2>Q. Mô hình ngôn ngữ</h2>
<div class="f">
<div>P(w₁…wₙ) = Π P(wᵢ | w₁…wᵢ₋₁) · Markov bậc k: ≈ P(wᵢ | k từ trước)</div>
<div><b>Bigram</b> P(wᵢ|wᵢ₋₁) = c(wᵢ₋₁wᵢ)/c(wᵢ₋₁) · Laplace (c + 1)/(c + |V|)</div>
<div><b>Perplexity</b> = 2^H = (Π pₜ)^(−1/T) — càng nhỏ càng tốt · RNN-LM: L = −ΣₜΣᵢ yᵢ⁽ᵗ⁾ log ŷᵢ⁽ᵗ⁾</div>
</div>
<div class="ex">&lt;s&gt; I am Sam &lt;/s&gt; · &lt;s&gt; Sam I am &lt;/s&gt; · &lt;s&gt; I do not like green eggs and ham &lt;/s&gt;: P(I|&lt;s&gt;) = 2/3, P(am|I) = 2/3, P(Sam|am) = 1/2, P(&lt;/s&gt;|Sam) = 1/2 → P(&lt;s&gt; I am Sam &lt;/s&gt;) = <b>1/9</b>. Xác suất 0.5 và 0.25 → PP = √8 = <b>2.83</b>.</div>
<ul class="small">
<li><b>Chọn n:</b> nhỏ → không bắt phụ thuộc xa ("The man who moves mountain begins…"); lớn → thưa |V|ⁿ → smoothing. Đánh giá extrinsic (tác vụ thật) vs intrinsic (perplexity).</li>
<li><b>RNN-LM:</b> x⁽¹⁾ = 0 / &lt;SOS&gt;, x⁽ᵗ⁺¹⁾ = từ đúng ở bước t; |V| = 8, H = 5 → Wₐₐ 5×5, Wₐₓ 8×5, W_y 5×8. Token &lt;NUM&gt;, &lt;UNK&gt;, &lt;EOS&gt;.</li>
<li><b>Sinh chuỗi:</b> greedy / beam / <b>random sampling theo CDF</b>: P = [.2,.01,.02,.1,…] → CDF [.2,.21,.23,.33,…], r ~ U[0,1] = 0.3 → từ thứ 4. Có thể gợi ý vài từ đầu. Mức ký tự: không &lt;UNK&gt;, từ vựng nhỏ, train lâu hơn.</li>
<li><b>Sửa lỗi:</b> P(tiền tố) tụt dưới ngưỡng (VD 1% của bước trước) → nghi từ sai; chọn ứng viên theo lĩnh vực: giọng nói → phát âm gần (pear/pair = pe-a), OCR → nét giống (1/l/I, 9/g/q), gõ phím → replace/transpose/delete/insert.</li>
</ul>
<p class="small"><b>Levenshtein</b> lev(i,j) = min(lev(i−1,j) + 1 [xóa], lev(i,j−1) + 1 [thêm], lev(i−1,j−1) + [aᵢ ≠ bⱼ] [thay]):</p>
<table class='num'><tr><th></th><th>∅</th><th>s</th><th>i</th><th>t</th><th>t</th><th>i</th><th>n</th><th>g</th></tr><tr><th>∅</th><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td></tr><tr><th>k</th><td>1</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td></tr><tr><th>i</th><td>2</td><td>2</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td></tr><tr><th>t</th><td>3</td><td>3</td><td>2</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td></tr><tr><th>t</th><td>4</td><td>4</td><td>3</td><td>2</td><td>1</td><td>2</td><td>3</td><td>4</td></tr><tr><th>e</th><td>5</td><td>5</td><td>4</td><td>3</td><td>2</td><td>2</td><td>3</td><td>4</td></tr><tr><th>n</th><td>6</td><td>6</td><td>5</td><td>4</td><td>3</td><td>3</td><td>2</td><td><b>3</b></td></tr></table>

<h2>R. Thiết kế mạng (ôn tập cuối khóa)</h2>
<ol class="small">
<li><b>Dữ liệu:</b> bảng → MLP · ảnh → CNN · chuỗi/văn bản → RNN/LSTM (hoặc CNN văn bản) · văn bản → văn bản: Seq2Seq.</li>
<li><b>Đầu ra:</b> hồi quy identity + MSE · nhị phân σ + BCE · K lớp softmax + CE · đa nhãn K σ · đa nhiệm L = L₁ + λL₂.</li>
<li><b>Tầng ẩn:</b> ReLU (tanh trong RNN); số tầng/nơ-ron là siêu tham số → chọn trên validation.</li>
<li><b>Chống overfit:</b> dropout, L2, early stopping, augmentation.</li>
<li><b>Huấn luyện:</b> Adam, mini-batch, LR schedule; dữ liệu thời gian → chia theo thời gian.</li>
</ol>
<div class="warn"><b>"Vì sao" hay hỏi:</b> hồi quy không dùng σ/ReLU ở đầu ra (ép (0,1)/cắt âm) · phân lớp dùng BCE thay MSE (không bị nhân σ′) · RNN &gt; trung bình embedding (giữ thứ tự) · LSTM &gt; RNN (đường cộng cₜ + cổng quên) · Seq2Seq nút thắt → attention · phát hiện bất thường theo phần dư chỉ cảnh báo <b>sau khi</b> có yₜ.</div>
</div>

</body></html>
"""

import re
_n = iter(range(0, 100))
HTML = re.sub(r"<h2>[0-9A-Z]+b?\. ", lambda m: f"<h2>{next(_n)}. ", HTML)
out = HTML.replace("__VALUE_TABLE__", VALUE_TABLE).replace("__LN_TABLE__", LN_TABLE).replace("__EXTRA_TABLE__", EXTRA_TABLE)
with open(os.path.join(HERE, "cheatsheet_M01-M05.html"), "w", encoding="utf-8") as fh:
    fh.write(out)
print("ok")
