#!/usr/bin/env python3
"""Sinh docs/02_sfmeca.md từ dữ liệu bên dưới. RPN = S x O x D được tính bằng mã, không gõ tay.

Thang điểm 1-10:
  S (mức nghiêm trọng): 10 = mất dữ liệu người dùng không phục hồi; 1 = không đáng kể.
  O (khả năng xảy ra): 10 = gần như chắc chắn; 1 = rất hiếm.
  D (khả năng phát hiện): 10 = không phát hiện được; 1 = chắc chắn bị phát hiện trước khi gây hại.
Ngưỡng hành động: RPN >= 100 hoặc S >= 9 thì bắt buộc có biện pháp và kiểm chứng.
"""
from pathlib import Path

# (id, module, chế độ lỗi, nguyên nhân, ảnh hưởng, S, O, D, biện pháp, S2, O2, D2, kiểm chứng)
ROWS = [
    ("F-01", "vault_checker / patcher", "Ghi đè hoặc làm hỏng note người dùng",
     "Ghi lại toàn bộ YAML; ghi không nguyên tử; mất điện giữa chừng",
     "Mất nội dung note, mất chú thích YAML", 10, 4, 6,
     "Mặc định chỉ đọc. Vá theo dòng. Ghi file tạm rồi đổi tên. Nạp lại kiểm chứng khóa khác không đổi.",
     10, 1, 2, "UT-PATCH-*, IT-APPLY-*"),
    ("F-02", "patcher", "Ghi đè thay đổi người dùng vừa sửa trong Obsidian",
     "Note đổi giữa lúc quét và lúc ghi", "Mất thay đổi mới", 9, 4, 7,
     "So mã băm sha256 trước khi ghi. Khác thì bỏ qua và báo.", 9, 1, 2, "UT-PATCH-HASH"),
    ("F-03", "patcher", "Áp dụng nhầm bản vá chưa duyệt",
     "Mã bản vá đổi giữa các lần chạy; cờ duyệt mơ hồ", "Sửa sai note", 9, 3, 5,
     "Mã bản vá là băm (note, thao tác), ổn định. Chỉ áp dụng mã nằm trong --approve.", 9, 1, 2, "UT-PATCH-ID, IT-APPLY-*"),
    ("F-04", "patcher", "Bản vá làm đổi định dạng/CRLF/BOM của note",
     "Ghi bằng chế độ văn bản, chuẩn hóa xuống dòng", "Diff Git lớn, đồng bộ xung đột", 6, 6, 4,
     "Đọc/ghi nhị phân, giữ kiểu xuống dòng và BOM, giữ nguyên phần thân.", 6, 2, 2, "UT-PATCH-CRLF"),
    ("F-05", "vault_checker", "Frontmatter YAML đọc sai kiểu (vấn đề 'Na Uy')",
     "YAML 1.1 hiểu No/Yes/On là logic", "Nhãn sai, báo lỗi sai", 6, 5, 6,
     "Kiểm tra kiểu trường, mã V-16, gợi ý đặt trong dấu nháy.", 6, 2, 2, "UT-FM-TYPES"),
    ("F-06", "vault_checker", "[[Note]] không có dấu nháy bị đọc thành danh sách lồng",
     "Đặc điểm YAML", "Quan hệ bị bỏ sót hoặc sai", 7, 7, 6,
     "Nhận diện dạng lồng, quy về [[Note]], báo V-12, vá thêm dấu nháy.", 7, 2, 2, "UT-FM-NESTED"),
    ("F-07", "vault_checker", "Nhiều cảnh báo giả từ so sánh với graph nhỏ",
     "Graph một thuật ngữ so với cả vault", "Người dùng bỏ qua báo cáo", 5, 8, 4,
     "Chỉ so với note đã ghép được vào graph. Hạ mức khi graph bị cắt.", 5, 3, 3, "UT-RULE-V06, IT-VAULT-*"),
    ("F-08", "vault_checker", "Ghép note với khái niệm sai",
     "Trùng nhãn, không có concept_id", "Đề xuất sửa sai", 7, 5, 5,
     "Ưu tiên concept_id. Khớp nhãn chỉ khi duy nhất. Mơ hồ thì không ghép.", 7, 2, 3, "UT-MATCH-*"),
    ("F-09", "vault_checker", "Phân giải wikilink khác Obsidian",
     "Bí danh, đường dẫn rút gọn, hoa thường", "Báo thiếu note giả hoặc bỏ sót", 6, 5, 5,
     "Bộ phân giải theo tên file, đường dẫn, aliases; kiểm thử riêng.", 6, 2, 2, "UT-LINK-*"),
    ("F-10", "vault_checker", "Vòng lặp broader gây treo hoặc tràn ngăn xếp",
     "Đệ quy trên dữ liệu có vòng", "Chương trình treo", 8, 4, 3,
     "Duyệt lặp (không đệ quy), có tập đã thăm; phát hiện bằng thành phần liên thông.", 8, 1, 1, "UT-CYCLE-*"),
    ("F-11", "vault_checker", "Vault lớn quét quá chậm",
     "Đọc lặp, regex không giới hạn", "Vượt 10 giây cho 1.000 note", 4, 4, 2,
     "Đọc một lần, biên dịch regex sẵn, bộ nạp YAML C nếu có; có test đo thời gian.", 4, 2, 1, "PT-1000"),
    ("F-12", "vault_checker", "Frontmatter khổng lồ hoặc bí danh YAML lồng gây cạn bộ nhớ",
     "Tệp độc hại hoặc hỏng", "Treo, hết RAM", 6, 2, 4,
     "Giới hạn 64 KiB cho khối frontmatter; chỉ dùng safe_load.", 6, 1, 2, "UT-FM-LIMIT"),
    ("F-13", "vault_checker", "Đi theo liên kết tượng trưng ra ngoài vault",
     "Symlink trỏ ra ngoài hoặc vòng lặp", "Đọc/ghi ngoài vault", 8, 2, 5,
     "Không theo symlink; kiểm tra đường dẫn thực nằm trong gốc vault trước khi ghi.", 8, 1, 1, "UT-SYMLINK"),
    ("F-14", "vault_checker", "Lỗi mã hóa UTF-8 làm dừng toàn bộ",
     "Tệp .md không phải UTF-8", "Dừng quét", 5, 3, 3,
     "Bắt lỗi từng file, ghi V-00, quét tiếp.", 5, 1, 1, "UT-ENCODING"),
    ("F-15", "resolver", "Chọn nhầm thực thể (nhiều nghĩa)",
     "Tự động chọn kết quả đầu", "Graph của khái niệm sai", 8, 5, 5,
     "Không đoán. Nhiều khớp chính xác thì mã 4 kèm danh sách; cần --id.", 8, 1, 2, "UT-RESOLVE-AMBIG"),
    ("F-16", "resolver", "Trang định hướng/thể loại thành ứng viên",
     "Khớp tên theo nhãn", "Graph rác", 6, 6, 4,
     "Lọc các lớp Q4167410, Q4167836, Q13406463, Q11266439.", 6, 2, 2, "UT-RESOLVE-FILTER"),
    ("F-17", "resolver", "Không khớp do hoa thường hoặc dấu tiếng Việt",
     "Nhãn Wikidata phân biệt hoa thường; NFC/NFD", "Báo không tìm thấy", 4, 6, 3,
     "Chuẩn hóa NFC; thử ba biến thể; gợi ý gần đúng.", 4, 2, 2, "UT-RESOLVE-CASE"),
    ("F-18", "http", "Bị chặn do thiếu User-Agent hoặc gọi quá nhanh",
     "Chính sách Wikimedia", "Lỗi 403/429 liên tục", 5, 7, 2,
     "User-Agent mô tả, giãn cách yêu cầu, tôn trọng Retry-After, thử lại có giới hạn.", 5, 2, 2, "UT-HTTP-RETRY"),
    ("F-19", "http", "Treo vô hạn khi mạng chậm",
     "Không đặt thời gian chờ", "Chương trình đứng", 5, 4, 2,
     "Thời gian chờ kết nối/đọc; giới hạn kích thước phản hồi.", 5, 1, 1, "UT-HTTP-LIMIT"),
    ("F-20", "http / cache", "Dùng dữ liệu cũ mà không biết",
     "Mạng lỗi, rơi về cache", "Quyết định dựa trên dữ liệu cũ", 5, 5, 6,
     "Cảnh báo, đánh dấu stale trong index và báo cáo.", 5, 5, 1, "UT-CACHE-STALE"),
    ("F-21", "cache", "Cache hỏng (ghi dở, JSON lỗi)",
     "Mất điện, hai tiến trình cùng ghi", "Lỗi phân tích hoặc dữ liệu sai", 6, 3, 5,
     "Ghi nguyên tử; đọc lỗi thì coi như không có và ghi đè.", 6, 1, 2, "UT-CACHE-CORRUPT"),
    ("F-22", "cache", "Hai lần chạy khác tham số dùng chung cache",
     "Khóa cache thiếu nguồn/độ sâu", "Kết quả sai", 7, 4, 6,
     "Khóa theo URL và tham số đã sắp xếp.", 7, 1, 2, "UT-CACHE-KEY"),
    ("F-23", "fetcher (Wikidata)", "Hiểu sai cấu trúc phản hồi hoặc mệnh đề deprecated",
     "Mệnh đề bị loại, thực thể bị gộp/xóa", "Quan hệ sai", 6, 5, 5,
     "Bỏ rank deprecated; theo chuyển hướng; xử lý thực thể 'missing'.", 6, 2, 3, "UT-WD-*"),
    ("F-24", "fetcher (Wikidata)", "Truy vấn SPARQL quá thời gian vì tập quá lớn",
     "Quan hệ ngược của lớp rất tổng quát", "Không có kết quả", 5, 5, 3,
     "LIMIT có ORDER BY, giới hạn theo --limit, xử lý lỗi từng truy vấn.", 5, 3, 2, "UT-WD-NARROWER"),
    ("F-25", "fetcher (DBpedia)", "broader rỗng vì bài viết không phải lớp",
     "Đặc tả dùng rdfs:subClassOf", "Graph thiếu cấu trúc", 5, 8, 3,
     "Dùng dct:subject cho bài viết, subClassOf cho lớp; ghi rõ trong báo cáo.", 5, 3, 2, "UT-DBP-*"),
    ("F-26", "fetcher (local)", "Nhãn tạm trùng cho nhiều khái niệm",
     "Lấy tên file làm nhãn", "Khái niệm không phân biệt được", 5, 6, 3,
     "Dùng phần cuối IRI làm nhãn tạm kèm cảnh báo.", 5, 2, 1, "UT-LOCAL-LABEL"),
    ("F-27", "fetcher (local)", "File .jsonld tự tải @context từ mạng khi đang --offline",
     "rdflib theo @context URL", "Vi phạm offline, rủi ro nội dung ngoài", 7, 3, 7,
     "Quét trước; từ chối @context là URL; giới hạn kích thước.", 7, 1, 1, "UT-LOCAL-CONTEXT"),
    ("F-28", "graph_builder", "Hợp nhất nhầm hai khái niệm khác nhau",
     "Ghép theo nhãn", "Graph sai", 8, 4, 6,
     "Chỉ ghép theo sameAs/exactMatch/liên kết Wikipedia; không ghép theo nhãn; cảnh báo K-03.", 8, 1, 2, "UT-MERGE-*"),
    ("F-29", "graph_builder", "Quan hệ không đối xứng hoặc đích ngoài tập giữ lại",
     "Cắt theo --limit", "JSON-LD tham chiếu nút không tồn tại", 6, 6, 4,
     "Tạo quan hệ ngược; xóa cạnh tới nút bị cắt và đếm.", 6, 1, 1, "UT-GRAPH-LIMIT"),
    ("F-30", "graph_builder", "related trùng quan hệ phân cấp (vi phạm SKOS S27)",
     "Dữ liệu nguồn", "Graph vi phạm chuẩn", 4, 5, 3,
     "Loại cạnh related trùng tổ tiên/hậu duệ, ghi vào danh sách đã loại.", 4, 1, 1, "UT-GRAPH-S27"),
    ("F-31", "graph_builder", "Nút không có nhãn",
     "Thực thể thiếu nhãn ngôn ngữ yêu cầu", "Vi phạm yêu cầu prefLabel", 4, 5, 2,
     "Nhãn theo ngôn ngữ đã yêu cầu (lang, en, vi); không có thì dùng mã làm nhãn và cảnh báo.", 4, 1, 1, "UT-GRAPH-LABEL"),
    ("F-32", "schema_mapper", "Gắn kiểu schema.org không tồn tại",
     "Gõ sai, tự bịa", "Dữ liệu không hợp lệ", 5, 3, 3,
     "Mọi kiểu phải nằm trong danh sách cho phép; sai thì lỗi nội bộ, không xuất.", 5, 1, 1, "UT-SCHEMA-VOCAB"),
    ("F-33", "schema_mapper", "Phân loại trừu tượng sai",
     "Hạt giống QID chưa kiểm chứng", "Phân loại sai (chỉ mang tính gợi ý)", 3, 5, 6,
     "Ghi rõ là phân loại gợi ý, cho cấu hình lại; hạt giống ghi chú cần kiểm chứng.", 3, 4, 3, "UT-SCHEMA-ABSTRACT"),
    ("F-34", "exporter", "JSON-LD không nạp được hoặc IRI sai",
     "Thiếu tiền tố trong context", "Graph vô dụng", 8, 6, 3,
     "Context đầy đủ; test nạp bằng rdflib và so IRI mong đợi.", 8, 1, 1, "UT-EXPORT-RDFLIB"),
    ("F-35", "exporter", "Tên file trùng hoặc không hợp lệ trên Windows",
     "Slug từ term", "Ghi đè graph khác, lỗi hệ điều hành", 6, 5, 4,
     "slug__mã, thay đ, tránh tên dành riêng, độ dài tối đa, băm dự phòng.", 6, 1, 1, "UT-SLUG-*"),
    ("F-36", "exporter", "Kết quả không lặp lại được",
     "Thứ tự tập hợp, thời gian chạy", "Khó kiểm thử, diff nhiễu", 4, 6, 4,
     "Sắp xếp toàn bộ, retrievedAt lấy từ cache, thời gian cố định qua biến môi trường.", 4, 1, 1, "UT-DETERMINISM, IT-DETERMINISM"),
    ("F-37", "exporter", "index.json bị hỏng khi hai lần chạy song song",
     "Ghi đồng thời", "Mất lịch sử", 4, 2, 5,
     "Ghi nguyên tử; đọc lỗi thì sao lưu .bad rồi tạo mới.", 4, 1, 2, "UT-INDEX-*"),
    ("F-38", "cli / config", "Cờ CLI không ghi đè được cấu hình",
     "Không phân biệt mặc định và giá trị gõ", "Hành vi bất ngờ", 4, 6, 4,
     "Mặc định đặt None; hợp nhất CLI, config, mặc định.", 4, 1, 1, "UT-CONFIG-*"),
    ("F-39", "cli / config", "Ghi ra thư mục không mong muốn (../, thư mục hệ thống, .obsidian)",
     "Đường dẫn tương đối độc hại hoặc nhầm", "Ghi file ngoài phạm vi", 8, 3, 4,
     "Chuẩn hóa đường dẫn; từ chối ghi vào .obsidian/.git; kiểm tra danh sách cho phép.", 8, 1, 1, "UT-PATH-GUARD"),
    ("F-40", "cli", "Mã thoát lẫn lộn làm CI hiểu sai",
     "argparse mã 2 trùng mã không tìm thấy", "CI sai", 5, 6, 3,
     "Bảng mã thoát riêng; lỗi tham số mã 64.", 5, 1, 1, "UT-EXITCODE"),
    ("F-41", "cli", "Output nằm trong Git rồi bị commit nhầm",
     "Quên .gitignore", "Rác trong kho", 3, 6, 3,
     "--check-gitignore: cảnh báo khi đang theo dõi hoặc chưa bị bỏ qua.", 3, 3, 1, "UT-GITIGNORE"),
    ("F-42", "vault_checker / report", "Báo cáo tạo liên kết ngược giả trong Obsidian",
     "Báo cáo dùng [[wikilink]]", "V-14 sai ở lần sau", 3, 6, 5,
     "Bọc wikilink trong dấu nháy ngược (không chèn ký tự ẩn); loại thư mục đầu ra khỏi quét.", 3, 1, 1, "UT-REPORT-NOLINK"),
    ("F-43", "http / cache (offline)", "Offline mà vẫn gọi mạng",
     "Quên kiểm tra ở một đường đi", "Vi phạm cam kết", 6, 3, 3,
     "Lớp HTTP chặn tuyệt đối khi offline; test chặn socket.", 6, 1, 1, "IT-OFFLINE"),
]


def rpn(s, o, d):
    return s * o * d


def need_action(s, r):
    return "BẮT BUỘC" if (r >= 100 or s >= 9) else "Nên làm"


def main():
    out = []
    w = out.append
    w("# Bước 2 — Phân tích SFMECA\n")
    w("SFMECA là phân tích chế độ lỗi, ảnh hưởng và mức nguy hại của phần mềm.")
    w("Mỗi dòng: một cách chương trình có thể sai, nguyên nhân, hậu quả, biện pháp, và test chứng minh biện pháp có tác dụng.\n")
    w("## Thang điểm\n")
    w("- **S** (nghiêm trọng): 10 là mất dữ liệu người dùng không phục hồi. 1 là không đáng kể.")
    w("- **O** (khả năng xảy ra): 10 là gần như chắc chắn. 1 là rất hiếm.")
    w("- **D** (khả năng phát hiện): 10 là không phát hiện được. 1 là chắc chắn bị phát hiện trước khi gây hại.")
    w("- **RPN** (chỉ số ưu tiên rủi ro) = S × O × D. Tối đa 1000.")
    w("- Bắt buộc có biện pháp khi RPN ≥ 100 hoặc S ≥ 9.")
    w("- Mục tiêu sau biện pháp: RPN < 100. Với S ≥ 9 thì O ≤ 1 và D ≤ 2.\n")
    w("Giá trị S, O, D là **đánh giá của người phân tích**, không đo được. Con số RPN do mã tính.\n")

    w("## Bảng chế độ lỗi\n")
    w("| Mã | Module | Chế độ lỗi | Nguyên nhân | Ảnh hưởng | S | O | D | RPN | Biện pháp | S' | O' | D' | RPN' | Kiểm chứng |")
    w("|---|---|---|---|---|--:|--:|--:|--:|---|--:|--:|--:|--:|---|")
    bad_after = []
    for (i, m, f, c, e, s, o, d, act, s2, o2, d2, ver) in ROWS:
        r1, r2 = rpn(s, o, d), rpn(s2, o2, d2)
        w(f"| {i} | {m} | {f} | {c} | {e} | {s} | {o} | {d} | **{r1}** | {act} | {s2} | {o2} | {d2} | **{r2}** | {ver} |")
        ok = r2 < 100 and (s2 < 9 or (o2 <= 1 and d2 <= 2))
        if not ok:
            bad_after.append((i, s2, o2, d2, r2))

    w("\n## Tổng hợp\n")
    before = [(rpn(r[5], r[6], r[7]), r[5], r[0]) for r in ROWS]
    after = [(rpn(r[9], r[10], r[11]), r[9], r[0]) for r in ROWS]
    must = [x for x in before if x[0] >= 100 or x[1] >= 9]
    w(f"- Số chế độ lỗi: **{len(ROWS)}**.")
    w(f"- Số dòng bắt buộc xử lý (RPN ≥ 100 hoặc S ≥ 9): **{len(must)}**.")
    w(f"- RPN lớn nhất trước biện pháp: **{max(b[0] for b in before)}**. Sau: **{max(a[0] for a in after)}**.")
    w(f"- Tổng RPN trước: **{sum(b[0] for b in before)}**. Sau: **{sum(a[0] for a in after)}**.")
    w(f"- Số dòng chưa đạt mục tiêu sau biện pháp: **{len(bad_after)}**.")
    if bad_after:
        for (i, s2, o2, d2, r2) in bad_after:
            w(f"  - {i}: S'={s2}, O'={o2}, D'={d2}, RPN'={r2}")

    w("\n## 10 rủi ro lớn nhất trước biện pháp\n")
    w("| Hạng | Mã | RPN | S | Mức xử lý |")
    w("|--:|---|--:|--:|---|")
    top = sorted(ROWS, key=lambda r: (-rpn(r[5], r[6], r[7]), r[0]))[:10]
    for k, r in enumerate(top, 1):
        rr = rpn(r[5], r[6], r[7])
        w(f"| {k} | {r[0]} | {rr} | {r[5]} | {need_action(r[5], rr)} |")

    w("\n## Rủi ro còn lại (chấp nhận có điều kiện)\n")
    w("- **F-20** (dữ liệu cũ): vẫn có thể xảy ra khi mạng lỗi. Chương trình báo rõ, người dùng quyết định.")
    w("- **F-33** (phân loại trừu tượng): hạt giống QID chưa kiểm chứng với Wikidata thật. Chỉ ảnh hưởng nhãn phân loại.")
    w("- **F-24, F-25**: phụ thuộc hành vi của dịch vụ ngoài. Chưa kiểm thử được với dịch vụ thật trong phiên này.")
    w("- Dữ liệu Wikidata và DBpedia có thể sai. Chương trình không xác minh được đúng/sai về mặt khái niệm.")

    w("\n## Cách dùng bảng này\n")
    w("- Mỗi mã `UT-*`, `IT-*`, `PT-*` trong cột cuối là tên nhóm test. Bước kiểm thử phải có test cho từng mã.")
    w("- Bảng chỉ tin được khi test chạy qua. Kết quả ở `docs/04_bao_cao_kiem_thu.md`.")

    Path(__file__).with_name("02_sfmeca.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("rows", len(ROWS), "bad_after", bad_after)
    print("max before", max(b[0] for b in before), "max after", max(a[0] for a in after))


if __name__ == "__main__":
    main()
