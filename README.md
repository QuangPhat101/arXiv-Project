# Đồ án Đối sánh Trích dẫn arXiv (Milestones 1, 2, 3)

Đồ án môn **Nhập môn Khoa học Dữ liệu** (Hệ Chuẩn) — Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM (HCMUS). Hệ thống xây dựng đường ống xử lý dữ liệu học thuật khép kín từ thu thập mã nguồn thô trên arXiv (**Milestone 1**), phân tích cấu trúc LaTeX phân cấp và chuẩn hóa thư mục tài liệu (**Milestone 2**), đến huấn luyện mô hình học máy đối sánh trích dẫn và xuất bản bộ dữ liệu Parquet lên Hugging Face (**Milestone 3**).

- **Báo cáo Jupyter Book (Milestone 1 & 2):** [quangphat101.github.io/arXiv-Report](https://quangphat101.github.io/arXiv-Report/) ([Kho lưu trữ báo cáo](https://github.com/QuangPhat101/arXiv-Report))
- **Kho mã nguồn chung (Milestone 1, 2, 3):** [QuangPhat101/arXiv-Project](https://github.com/QuangPhat101/arXiv-Project)

---

## 1. Thành viên Nhóm & Bộ dữ liệu Hugging Face

Mỗi thành viên phụ trách **5,000 bài báo arXiv** (tổng **20,000 bài**, **32,910 phiên bản**) và xuất bản đầy đủ 6 bảng Parquet (`papers`, `references`, `elements`, `hierarchy`, `bibtex`, `predictions`) trên tài khoản Hugging Face cá nhân:

| MSSV | Họ và tên | Dải arXiv ID (5,000 bài) | Bộ dữ liệu Hugging Face (Public) |
| :--- | :--- | :--- | :--- |
| `24120076` | Nguyễn Đức Anh Khôi | `2506.05788` – `2506.10787` | [domi301205/arxiv-citation-matching-khoi](https://huggingface.co/datasets/domi301205/arxiv-citation-matching-khoi) |
| `24120117` | Nguyễn Quang Phát | `2505.10666` – `2505.15665` | [QuangPhat101/24120117](https://huggingface.co/datasets/QuangPhat101/24120117) |
| `24120168` | Đoàn Ngọc Bảo | `2503.21914` – `2504.02522` | [doanbao3003/arxiv-citation-matching-bao](https://huggingface.co/datasets/doanbao3003/arxiv-citation-matching-bao) |
| `24120192` | Trần Nguyễn Quốc Khánh | `2503.01914` – `2503.06913` | [KhanhTran1307/24120192](https://huggingface.co/datasets/KhanhTran1307/24120192) |

---

## 2. Cấu trúc Thư mục Dự án

```text
.
├── src/
│   ├── crawler.py              # M1: Điều phối luồng thu thập tuần tự & song song 3 giai đoạn
│   ├── discovery.py            # M1: Truy vấn metadata & danh sách phiên bản v1..vN từ arXiv API
│   ├── downloader.py           # M1: Tải mã nguồn .tar.gz có HTTP Range Resume (206)
│   ├── extractor.py            # M1: Giải nén chọn lọc .tex/.bib, chống Zip Slip, phân loại PDF_ONLY
│   ├── references.py           # M1: Truy vấn Semantic Scholar Graph API với backoff & jitter
│   ├── profiler.py             # M1: Đo thời gian từng pha & bộ nhớ RSS qua psutil
│   ├── utils.py                # M1: RateLimiter đồng bộ đa luồng & retry_with_backoff
│   ├── parser.py               # M2: Dò đường biên dịch LaTeX, dựng cây elements & hierarchy
│   ├── bibtex_parser.py        # M2: Trích xuất .bib/\bibitem/.bbl, hợp nhất trường & đổi khóa \cite
│   ├── run_m2_pipeline.py      # M2: Chạy đường ống phân tích M2 song song theo bài báo
│   ├── export_hf_tables.py     # M2: Xuất 5 bảng Parquet M1/M2 chuẩn schema Hugging Face + audit.json
│   ├── matching.py             # M3: Chuẩn hóa tiêu đề, họ tác giả & bộ xếp hạng heuristic nền
│   ├── prepare_dataset.py      # M3: Đồng bộ nhãn nhóm, đối soát khóa BibTeX & chia train/valid/test
│   ├── train_matching.py       # M3: Trích xuất 8 đặc trưng, huấn luyện LogReg & XGBoost, chấm MRR@5
│   ├── export_predictions.py   # M3: Xuất bảng predictions top-5 Parquet theo schema nộp bài
│   └── requirements.txt        # Toàn bộ thư viện tái lập môi trường (M1, M2, M3 & Notebooks)
├── notebooks/
│   ├── milestone1_statistics.ipynb        # Thống kê tập dữ liệu 20,000 bài M1 (đồng bộ sang arXiv-Report)
│   ├── milestone1_benchmark.ipynb         # Phân tích benchmark phân tán M1 (đồng bộ sang arXiv-Report)
│   ├── milestone2_statistics.ipynb        # Thống kê cây phân cấp & khử trùng lặp M2 (đồng bộ arXiv-Report)
│   ├── milestone2_benchmark.ipynb         # Phân tích hiệu năng & nén lưu trữ M2 (đồng bộ arXiv-Report)
│   ├── run_m2_m3_colab_kaggle.ipynb       # Runner xuất Parquet M1/M2 & đo RAM/Wall-clock trên Colab CPU
│   └── train_citation_matching_kaggle.ipynb # Notebook huấn luyện & đánh giá M3 trên Kaggle/Local
├── tests/                      # Bộ kiểm thử đơn vị & nghiệm thu tự động (M1, M2, M3)
├── .gitignore
└── README.md
```

---

## 3. Cài đặt Môi trường & Kiểm thử

Yêu cầu **Python >= 3.10**. Khởi tạo môi trường ảo và cài đặt một tệp phụ thuộc duy nhất:

```bash
python3 -m venv .venv
source .venv/bin/activate        # Trên Windows: .\.venv\Scripts\activate
pip install -r src/requirements.txt
```

Chạy toàn bộ kiểm thử tự động:

```bash
python -m unittest discover -s tests -v
python -m unittest discover -s tests -p m2_acceptance.py -v
python -m unittest discover -s tests -p test_benchmark_notebook.py -v
```

---

## 4. Hướng dẫn Thực thi Đường ống (Milestones 1 & 2)

### Milestone 1 — Thu thập dữ liệu song song (`src/crawler.py`)
```bash
python -m src.crawler \
  --month 2506 --start 05788 --end 10787 \
  --output ./data --parallel --download-workers 2 --s2-workers 1 \
  --s2-api-key "$S2_API_KEY" --profile --profile-output stats.json
```
- Lưu `100%` tài liệu tham khảo từ Semantic Scholar vào `references.json` cục bộ; chỉ lọc giữ các tham chiếu có `ref_arxiv_id` khi xuất bảng `references` Parquet.
- Kết quả chiến dịch **20,000 bài** trên 4 máy ảo Colab CPU: **91.44% SUCCESS** (`18,287` bài), tốc độ trung bình **8.17 giây/bài**, bộ nhớ đỉnh **51.22 MiB**, giảm **92.61%** dung lượng lưu trữ (`147.97 GB` $\rightarrow$ `10.93 GB`).

### Milestone 2 — Phân tích cú pháp & Xuất 5 bảng Parquet (`src/export_hf_tables.py`)
```bash
python -m src.export_hf_tables --data-dir ./data --output-dir ./outputs_m2_hf --workers 4
```
- Hoặc mở [notebooks/run_m2_m3_colab_kaggle.ipynb](notebooks/run_m2_m3_colab_kaggle.ipynb) trên **Google Colab CPU** để vừa xuất 5 bảng Parquet M1–M2 vừa ghi nhận tự động `m2_colab_benchmark_stats.json` (Wall-clock & Peak RSS cây tiến trình).
- Thống kê trên **20,000 bài** (**32,910 phiên bản**): dựng cây thành công **30,675/30,695** phiên bản có LaTeX (**99.93%**), khử trùng lặp xuyên phiên bản từ `12,860,547` nút xuống `8,628,421` phần tử (**giảm 32.91%** toàn tập, **46.70%** trên `8,135` bài đa phiên bản) và hợp nhất `812,394` mục `bibtex`.
- Benchmark thực tế trọn bộ **20,000 bài** trên **Google Colab CPU** (`Intel(R) Xeon(R) CPU @ 2.20GHz`, 2 vCPU, 2 worker): hoàn tất trong **45.48 phút** (`2,728.96` giây), tốc độ **136.45 ms/bài** (`7.33 bài/giây`), bộ nhớ đỉnh toàn cây tiến trình **Peak RSS = 1,395.00 MiB** (trung bình `741.50 MiB`).

---

## 5. Tài liệu Kỹ thuật Milestone 3 — Đối sánh Trích dẫn (Citation Matching)

### 5.1. Phát biểu bài toán & Làm sạch dữ liệu
Với mỗi bài báo có $m$ mục BibTeX chuẩn hóa từ Milestone 2 và $n$ tham chiếu có `ref_arxiv_id` từ Milestone 1, không gian ứng viên nội bài là ma trận $m \times n$ cặp `(citation_entry, candidate_reference)`. Mục tiêu là xếp hạng đúng `ref_arxiv_id` tương ứng vào top-5 (`cand_1`..`cand_5`) và loại bỏ các trích dẫn ngoài kho arXiv (`no_match`) khi triển khai end-to-end.

Tiền xử lý văn bản (`src/matching.py`, `src/train_matching.py`):
- `normalize_title`: đưa về chữ thường, loại bỏ ký tự không phải chữ-số, gộp khoảng trắng thừa.
- `extract_last_names`: trích xuất tập họ tác giả đã chuẩn hóa để đối chiếu đồng tác giả bất chấp khác biệt viết tắt tên đệm (ví dụ `J. Wei` vs `Jason Wei`).
- `_parse_ref_year`: chuẩn hóa năm công bố từ chuỗi `ref_submission_date[:4]` của Semantic Scholar.

### 5.2. Xây dựng Tập nhãn Ground Truth & Phân chia Tập Dữ liệu
Toàn nhóm gán nhãn và chuẩn hóa trên tổng cộng **2,018 bài báo** thuộc cả 4 phân vùng:
- **Tập gán nhãn thủ công (`manual` — 20 bài, 966 mục BibTeX, 692 cặp khớp arXiv):** Mỗi thành viên gán nhãn và kiểm chứng trực tiếp **5 bài báo** (mỗi bài đều có từ **22 đến 45 cặp khớp arXiv** đã đối chiếu thủ công, tổng mỗi người từ **127 đến 221 cặp khớp**, vượt mức tối thiểu $\ge 20$ cặp/bài và $\ge 100$ cặp/người theo quy định Q&A).
- **Tập gán nhãn tự động (`auto` — 1,998 bài, 104,654 mục BibTeX):** Đạt **> 10%** tổng kho còn lại (`1,998 / 19,980`), được gán nhãn bằng bộ luật tiền định dựa trên `arXiv ID` tường minh trong `url/doi/journal` (nếu nằm trong pool tham chiếu của chính bài nguồn) hoặc khớp chính xác `normalize_title` kèm giao họ tác giả duy nhất.

Định dạng nhãn trung gian chuẩn hóa trong `labels.parquet`:
- `paper_arxiv_id` (`string`), `citation_key` (`string`), `groundtruth_arxiv_id` (`string`, rỗng khi `none`), `label_status` (`matched` hoặc `none`), `usable_label` (`bool`), `label_kind` (`manual` / `auto`), `label_provenance` (`human` / `auto_m2`).

**Chiến lược chia tập độc lập cấp bài báo (`seed = 42`):**
- **Tập Train:** `2,002` bài (`12` manual + `1,990` auto; `100,053` truy vấn, `3,509,170` cặp huấn luyện gồm `40,550` cặp dương tính). *(Các bài auto quá lớn trên train được lấy mẫu giới hạn `MAX_TRAIN_PAIRS_PER_PAPER = 50,000` giữ nguyên toàn bộ ứng viên mỗi truy vấn; valid và test không giới hạn).*
- **Tập Validation:** `8` bài (`4` manual + `4` auto, mỗi thành viên 1+1; `479` truy vấn, `278` cặp dương tính).
- **Tập Test:** `8` bài (`4` manual + `4` auto, mỗi thành viên 1+1; `316` truy vấn, `180` cặp dương tính).
- Sau khi huấn luyện chung trên pool toàn nhóm, mô hình chấm điểm và rã bảng `predictions` về đúng dải ID cá nhân của từng thành viên (`500` bài cho Khôi, Bảo, Khánh; `518` bài cho Phát).

### 5.3. Thiết kế & Thuyết minh 8 Đặc trưng (Feature Engineering & Justification)

> **Thiết kế chống rò rỉ định danh (Zero Identifier Leakage):** Nhóm **loại bỏ hoàn toàn `url`, `doi`, `eprint`** khỏi không gian đặc trưng đầu vào của cả Logistic Regression lẫn XGBoost (chỉ dùng quy tắc này ở khâu tạo nhãn `auto`). Thiết kế này ngăn mô hình học vẹt mã định danh (*shortcut learning*), buộc mô hình học cách đối sánh ngữ nghĩa văn bản thực thụ từ `title`, `authors` và `year`.

| STT | Tên đặc trưng | Định nghĩa toán học / Logic | Lý do thiết kế & Ca khó xử lý | Trọng số thô LogReg | Gain XGBoost |
| :-: | :--- | :--- | :--- | ---: | ---: |
| 1 | `exact_title` | $\mathbb{I}[\text{norm}(T_{\text{bib}}) = \text{norm}(T_{\text{ref}})]$ | Bắt chính xác các trích dẫn giữ nguyên văn tiêu đề sau chuẩn hóa dấu câu. | `+7.282` | `13,895.07` |
| 2 | `char_ngram_tfidf` | Cosine TF-IDF trên ký tự 3-4 grams (IDF theo pool tham chiếu của từng bài nguồn) | **Trụ cột chống nhiễu:** bền vững trước lỗi dính từ, thiếu dấu cách, ký tự LaTeX sót khi parse `\bibitem` hoặc gạch nối (*Chain-of-thought* vs *Chain of Thought*). | `+5.307` | `674.81` |
| 3 | `author_jaccard` | $J(S_{\text{bib}}, S_{\text{ref}})$ = số họ tác giả chung / số họ tác giả trong hợp hai tập | Phân giải các bài trùng tên chung chung (*"A Survey on LLMs"*) hoặc bài đổi tiêu đề khi đăng hội nghị nhưng giữ nguyên nhóm tác giả. | `+6.472` | `70.00` |
| 4 | `raw_seq_ratio` | Tỷ lệ `SequenceMatcher` trên chuỗi tiêu đề chuẩn hóa | Nhạy với **trật tự tuyến tính** của cụm từ, phân biệt các bài dùng chung tập từ vựng nhưng khác cấu trúc câu. | `-0.922` *(hiệu chỉnh cộng tuyến với char-ngram)* | `49.40` |
| 5 | `token_cosine` | Cosine trên tần suất từ (bag-of-words) | Bền vững khi tiêu đề bị đảo trật tự mệnh đề hoặc lược bỏ tiêu đề phụ. | `-1.349` | `6.89` |
| 6 | `year_diff` | $\min(\text{abs}(y_{\text{bib}} - y_{\text{ref}}) / 10,\ 1.0)$ (`1.0` nếu thiếu) | Phạt các ứng viên có năm công bố chênh lệch quá xa so với tài liệu trích dẫn. | `-0.645` | `13.33` |
| 7 | `year_score` | Theo độ lệch năm $d$: `1.0` nếu $d=0$, `0.90` nếu $d=1$, `0.60` nếu $d=2$, `max(0, 1 - 0.20*d)` nếu $d \ge 3$; `0.50` nếu thiếu năm | Thưởng độ khớp thời gian đồng thời tách biệt rạch ròi trường hợp thiếu `year` trong `\bibitem` với trường hợp sai lệch năm thực sự. | `+1.203` | `12.39` |
| 8 | `roman_mismatch` | $\mathbb{I}[P_{\text{bib}} \neq \emptyset \land P_{\text{ref}} \neq \emptyset \land P_{\text{bib}} \neq P_{\text{ref}}]$ | Phạt cực nặng (`-6.46` trên LogReg) khi xung đột số phần/tập (*Part I* vs *Part II*, *Vol. 1* vs *Vol. 2*) — ca dễ đánh lừa mọi độ đo chuỗi thông thường. | **`-6.460`** | `0.00` *(hiếm xuất hiện trên nhánh split cuối)* |

### 5.4. Kết quả Đánh giá Thực nghiệm & Phân tích Lỗi

Huấn luyện và đánh giá lại trên bộ chuẩn hóa **2,018 bài** (`train_matching.py`, `XGBoost best_iteration = 453`, ngưỡng từ chối `no_match` tối ưu trên Validation: Heuristic `4.10`, LogReg `0.05`, XGBoost `0.24`):

- **Chỉ số chính thức `MRR@5` (theo Q&A môn học):** Tính trên tập truy vấn hợp lệ Q có đáp án arXiv trong pool (`|Q| = 180` trên Test: `135` Manual + `45` Auto).
- **Chỉ số mở rộng Open-set (`MRR@5 All` & `E2E Accuracy`):** Đánh giá toàn diện trên cả `316` dòng Test (bao gồm `136` trích dẫn ngoài kho arXiv có nhãn `no_match`, nơi trần lý thuyết của `MRR@5 All` bằng $180/316 = 0.5696$).

| Mô hình | MRR@5 Chính thức (180 truy vấn) | MRR@5 (Manual, $135$) | MRR@5 (Auto, $45$) | Hit@1 | Hit@5 | MRR@5 All (316 truy vấn) | E2E Accuracy | Matched F1 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Heuristic Baseline | 0.9944 | 1.0000 | 0.9778 | 0.9944 | 0.9944 | 0.5665 | 0.9905 | 0.9916 |
| Logistic Regression | **1.0000** | **1.0000** | **1.0000** | **1.0000** | **1.0000** | **0.5696** | 0.9873 | 0.9888 |
| **XGBoost (Bản xuất HF)** | **1.0000** | **1.0000** | **1.0000** | **1.0000** | **1.0000** | **0.5696** | **0.9937** | **0.9944** |

**Phân tích hiệu năng và lỗi còn sót:**
1. **Xếp hạng (`MRR@5 = 1.0000`):** Cả Logistic Regression và XGBoost đều xếp đúng 100% cặp trích dẫn có đáp án arXiv lên vị trí **Top 1** ngay cả khi không được tiếp cận `url/doi/eprint`, vượt qua ca nhiễu mà Heuristic Baseline xếp trượt ở tập Auto của Khánh.
2. **Phân loại ngưỡng từ chối (`E2E Accuracy = 99.37%`):** Trên toàn bộ `316` truy vấn Test, XGBoost đạt `100%` độ chính xác trên lớp `none` (`none_accuracy = 1.0000`) và chỉ bỏ sót **2/180** cặp dương tính dưới ngưỡng `0.24` (do khác biệt lớn về tiêu đề giữa bản trích dẫn và bản preprint arXiv).

### 5.5. Lệnh Chạy Lại Huấn luyện & Xuất Bảng `predictions`

```bash
# 1. Đặt gói nhãn các thành viên vào data/members/{phat,khoi,bao,khanh}/ rồi chuẩn hóa tập huấn luyện
python -B -m src.prepare_dataset --members-dir data/members --output-dir kaggle_dataset

# 2. Huấn luyện Heuristic, Logistic Regression & XGBoost
python -B -m src.train_matching --dataset-dir kaggle_dataset --output-dir outputs_m3/audited --workers 6

# 3. Xuất bảng predictions/part-00000.parquet theo schema Hugging Face
python -B -m src.export_predictions \
  --dataset-dir kaggle_dataset \
  --bibtex outputs_m2_hf/data/bibtex \
  --model outputs_m3/audited/xgboost_model.json \
  --output outputs_m3/predictions/part-00000.parquet \
  --workers 6
```
