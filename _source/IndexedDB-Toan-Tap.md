---
title: "IndexedDB Toàn Tập: Kiến Trúc, Vòng Đời & Thực Hành"
tags:
  - web-development
  - browser-storage
  - indexeddb
  - javascript
  - offline-first
created: 2026-11-19
aliases:
  - IndexedDB
  - Indexed Database API
type: source
domain: programming
cluster: Database
---

# IndexedDB Toàn Tập: Kiến Trúc, Vòng Đời & Thực Hành

> [!abstract] Tóm tắt nhanh
> **IndexedDB** là một cơ sở dữ liệu NoSQL hướng đối tượng được tích hợp sẵn ngay trong trình duyệt web. Nó cho phép lưu trữ dung lượng lớn dữ liệu có cấu trúc (Object, File, Blob), hỗ trợ lập chỉ mục (Index) để truy vấn nhanh và hoạt động hoàn toàn bất đồng bộ (Asynchronous) dựa trên cơ chế giao dịch (Transaction).

---

## 1. Nguồn gốc & Lịch sử hình thành

Trước khi có IndexedDB, các trình duyệt từng thử nghiệm chuẩn **Web SQL Database** (dựa trên SQLite). Tuy nhiên, chuẩn này nhanh chóng bế tắc:
* Các trình duyệt (Chrome, Safari, Opera) đều phụ thuộc vào cùng một mã nguồn SQLite duy nhất thay vì tự phát triển engine độc lập.
* Tổ chức **W3C** yêu cầu một tiêu chuẩn web mở phải có ít nhất hai bản triển khai độc lập. Do Mozilla (Firefox) và Microsoft (IE) từ chối hỗ trợ SQLite, W3C chính thức khai tử Web SQL vào tháng 11/2010.

**Các cột mốc chính của IndexedDB:**
* **2009:** Kỹ sư Nikunj Mehta tại **Oracle** đề xuất bản nháp đầu tiên mang tên *WebSimpleDB*, sau đổi tên thành **Indexed Database API (IndexedDB)** với mô hình NoSQL (Key–Value kết hợp Index).
* **2011–2012:** Firefox (bản 4), Chrome (bản 11) và IE (bản 10) lần lượt tích hợp.
* **Tháng 1/2015:** W3C công nhận **IndexedDB 1.0** là tiêu chuẩn chính thức.
* **2018 – nay:** Nâng cấp lên **IndexedDB 2.0** (bổ sung `getAll()`, đổi tên index/object store, khóa nhị phân) và **IndexedDB 3.0** nhằm tối ưu hiệu năng cho Progressive Web Apps (PWA) và ứng dụng Local-first.

---

## 2. Kiến trúc dữ liệu 4 tầng

Dữ liệu trong IndexedDB được tổ chức phân cấp chặt chẽ:

1. **Origin (Nguồn gốc):** Tuân thủ chính sách cùng nguồn gốc (*Same-Origin Policy* — gồm `protocol` + `domain` + `port`). Trang web này không thể đọc IndexedDB của trang web khác.
2. **Database (Cơ sở dữ liệu):** Mỗi origin có thể chứa nhiều database. Mỗi database có một **tên** và một **số phiên bản (`version`)** nguyên dương (`1, 2, 3...`).
3. **Object Store (Kho đối tượng):** Tương đương với `Table` trong SQL hoặc `Collection` trong MongoDB. Nơi chứa các bản ghi dưới dạng cặp `Key - Value`.
4. **Index (Chỉ mục):** Một Object Store phụ ánh xạ một thuộc tính cụ thể của object (ví dụ: `email`, `createdAt`) tới khóa chính, giúp tìm kiếm nhanh mà không cần duyệt toàn bộ dữ liệu.

---

## 3. Cơ chế hoạt động bên trong (Under the Hood)

### 3.1. Tuần tự hóa bằng Structured Clone Algorithm
Thay vì dùng `JSON.stringify()`, trình duyệt sử dụng thuật toán **[[_source/Structured-Clone-Algorithm|Structured Clone]]** để sao chép sâu dữ liệu sang dạng nhị phân. Nhờ đó, IndexedDB lưu trực tiếp được các kiểu dữ liệu phức tạp mà JSON không hỗ trợ:
* `Date`, `RegExp`, `Map`, `Set`
* `ArrayBuffer`, `TypedArray`
* `Blob`, `File`, `ImageData`

### 3.2. Storage Engine vật lý trên ổ cứng
Trình duyệt sử dụng các engine lưu trữ cấp thấp để ghi dữ liệu xuống thư mục Profile người dùng:
* **Chrome / Edge (Chromium):** Dùng **LevelDB** (cấu trúc cây LSM-tree tối ưu tốc độ ghi) kết hợp lưu các `Blob`/`File` lớn thành tệp riêng biệt.
* **Firefox & Safari:** Dùng **SQLite** ở tầng dưới để quản lý dữ liệu IndexedDB.

### 3.3. Vòng đời thực thi 4 bước
1. **Mở kết nối & Nâng cấp Schema (`open` & `onupgradeneeded`):**
   * Khi gọi `indexedDB.open("AppDB", 1)`, nếu DB chưa tồn tại hoặc `version` truyền vào lớn hơn bản hiện tại, sự kiện `onupgradeneeded` sẽ kích hoạt.
   * **Lưu ý:** Đây là *nơi duy nhất* được phép tạo, sửa hoặc xóa `Object Store` và `Index`.
2. **Tạo Transaction (Giao dịch):**
   * Mọi thao tác đọc/ghi đều phải nằm trong một `transaction` với chế độ `readonly` (chạy song song) hoặc `readwrite` (khóa độc quyền Object Store đang tác động).
   * Đảm bảo tính chất **ACID**: nếu một lệnh bị lỗi, toàn bộ transaction tự động `rollback`.
3. **Thực thi Request bất đồng bộ & Cursor:**
   * Các hàm `add()`, `put()`, `get()`, `delete()` trả về đối tượng `IDBRequest` chạy trên luồng nền (không làm treo UI).
   * Khi duyệt tập dữ liệu lớn, **Cursor** (con trỏ) đọc tuần tự từng bản ghi thay vì tải toàn bộ vào RAM.
4. **Auto-commit:**
   * Transaction tự động commit ngay khi hàng đợi sự kiện (event loop) trống và không còn request nào chờ xử lý.

---

## 4. Khi nào IndexedDB bị mất dữ liệu?

> [!warning] Cơ chế lưu trữ Best-Effort
> Mặc định, dữ liệu IndexedDB thuộc nhóm **Best-Effort** (nỗ lực tốt nhất). Trình duyệt có quyền tự động xóa dữ liệu này mà không cần hỏi ý kiến người dùng trong một số tình huống.

Các nguyên nhân gây mất dữ liệu phổ biến:
* **Người dùng xóa thủ công:** Xóa dữ liệu duyệt web (Clear site data / Cache) hoặc gỡ cài đặt trình duyệt.
* **Chế độ ẩn danh (Incognito / Private):** Dữ liệu bị giới hạn dung lượng và bị xóa sạch ngay khi đóng toàn bộ cửa sổ ẩn danh.
* **Áp lực bộ nhớ (Storage Pressure):** Khi ổ cứng thiết bị sắp đầy, trình duyệt sẽ kích hoạt cơ chế dọn dẹp theo chính sách LRU (xóa dữ liệu của các trang ít truy cập nhất). Khi xóa, trình duyệt sẽ xóa **toàn bộ dữ liệu của cả origin** để tránh làm hỏng tính toàn vẹn dữ liệu.
* **Chính sách chống theo dõi của Safari (ITP):** Trên Safari (iOS/macOS), dữ liệu lưu trữ phía script của một trang web không có tương tác trực tiếp từ người dùng trong vòng **7 ngày** có thể bị tự động xóa (trừ khi ứng dụng được thêm vào màn hình chính - Add to Home Screen).
* **Lỗi nâng cấp phiên bản hoặc Quota:** Vượt quá hạn mức gây lỗi `QuotaExceededError`, hoặc lỗi logic trong sự kiện `onupgradeneeded`.

### Giải pháp hạn chế mất dữ liệu
1. **Xin quyền lưu trữ bền vững (`Persistent Storage`):**
   ```javascript
   if (navigator.storage && navigator.storage.persist) {
     const isPersisted = await navigator.storage.persist();
     console.log(`Trạng thái lưu trữ bền vững: ${isPersisted}`);
   }
   ```
2. **Kiểm tra dung lượng còn trống:**
   ```javascript
   const estimate = await navigator.storage.estimate();
   console.log(`Đã dùng: ${estimate.usage} / Hạn mức: ${estimate.quota} bytes`);
   ```
3. **Đồng bộ Cloud:** Luôn coi IndexedDB là bộ nhớ đệm cục bộ (Local Cache) và đồng bộ dữ liệu quan trọng lên máy chủ định kỳ.

---

## 5. So sánh IndexedDB với các công nghệ lưu trữ khác

| Tiêu chí | IndexedDB | LocalStorage | Cache Storage | OPFS (Origin Private File System) |
| :--- | :--- | :--- | :--- | :--- |
| **Kiểu dữ liệu** | Object, File, Blob (NoSQL) | Chuỗi (`String`) | Cặp HTTP `Request`/`Response` | Hệ thống tệp & thư mục ảo |
| **Dung lượng** | Rất lớn (tính bằng GB) | Nhỏ (~5 – 10 MB) | Rất lớn (chung quota IndexedDB) | Rất lớn (tính bằng GB) |
| **Cơ chế thực thi** | Bất đồng bộ (Async) | Đồng bộ (Sync - chặn UI) | Bất đồng bộ (Async) | Bất đồng bộ & Đồng bộ (trong Worker) |
| **Trường hợp sử dụng** | Dữ liệu nghiệp vụ phức tạp, offline app | Cài đặt UI nhỏ (theme, ngôn ngữ) | Tài nguyên tĩnh PWA (JS, CSS, ảnh) | Xử lý video/ảnh nặng, chạy SQLite Wasm |

---

## 6. Ví dụ Code Thực Tế

### 6.1. Sử dụng IndexedDB thuần (Vanilla JS)
```javascript
// 1. Mở hoặc tạo Database
const request = indexedDB.open("NotesDB", 1);

// 2. Tạo Object Store và Index khi khởi tạo hoặc nâng cấp version
request.onupgradeneeded = (event) => {
  const db = event.target.result;
  if (!db.objectStoreNames.contains("notes")) {
    const store = db.createObjectStore("notes", { keyPath: "id", autoIncrement: true });
    store.createIndex("by_tag", "tag", { unique: false });
  }
};

// 3. Thao tác thêm và đọc dữ liệu
request.onsuccess = (event) => {
  const db = event.target.result;

  // Mở transaction ghi dữ liệu
  const tx = db.transaction("notes", "readwrite");
  const store = tx.objectStore("notes");

  store.add({
    title: "Ghi chú học IndexedDB",
    tag: "tech",
    createdAt: new Date()
  });

  tx.oncomplete = () => {
    console.log("Đã lưu ghi chú thành công!");
  };
};

request.onerror = (event) => {
  console.error("Lỗi IndexedDB:", event.target.error);
};
```

### 6.2. Sử dụng thư viện Dexie.js (Khuyên dùng cho dự án thực tế)
Vì API thuần dùng mô hình sự kiện (`onsuccess`/`onerror`) khá dài dòng, lập trình viên thường dùng **Dexie.js** để viết theo cú pháp `async/await` hiện đại:

```javascript
import Dexie from 'dexie';

// Khai báo Database và Schema cực kỳ ngắn gọn
const db = new Dexie('NotesDB');
db.version(1).stores({
  notes: '++id, title, tag, createdAt' // ++id là khóa chính tự tăng, các trường sau là Index
});

// Thao tác CRUD với async/await
async function manageNotes() {
  // Thêm dữ liệu
  const id = await db.notes.add({
    title: 'Dùng Dexie.js rất gọn',
    tag: 'javascript',
    createdAt: new Date()
  });

  // Truy vấn theo Index
  const jsNotes = await db.notes.where('tag').equals('javascript').toArray();
  console.log(jsNotes);
}
```

---

## 7. Tài liệu chính thức để tham khảo mở rộng

* **Tiêu chuẩn kỹ thuật (W3C Specification):**
  * [W3C Indexed Database API 3.0 Specification](https://w3c.github.io/IndexedDB/) — Tài liệu đặc tả kỹ thuật chuẩn gốc của W3C.
* **Tài liệu hướng dẫn & API Reference (MDN & Google):**
  * [MDN Web Docs: IndexedDB API](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API) — Tài liệu đầy đủ nhất về các interface (`IDBDatabase`, `IDBTransaction`, `IDBCursor`).
  * [MDN Web Docs: Storage Quotas and Eviction Criteria](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria) — Giải thích chi tiết cơ chế tính dung lượng và khi nào trình duyệt xóa dữ liệu.
  * [web.dev: IndexedDB Best Practices (Google)](https://web.dev/articles/indexeddb) — Hướng dẫn tối ưu hiệu năng và tránh các bẫy thường gặp từ đội ngũ Chrome.
* **Thư viện Wrapper phổ biến nhất:**
  * [idb (by Jake Archibald - Google)](https://github.com/jakearchibald/idb) — Thư viện siêu nhẹ (~1.2 KB) bọc IndexedDB thành Promise chuẩn.
  * [Dexie.js Official Documentation](https://dexie.org/) — Thư viện mạnh mẽ nhất cho IndexedDB, hỗ trợ truy vấn phức tạp và đồng bộ dữ liệu.
