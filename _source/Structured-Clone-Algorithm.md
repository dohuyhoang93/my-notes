---
title: Thuật toán Structured Clone (Structured Clone Algorithm)
tags:
  - javascript
  - browser
  - indexeddb
  - serialization
  - web-api
aliases:
  - Structured Clone
  - StructuredSerialize
  - structuredClone
type: source
domain: programming
cluster: algorithms
---

# Thuật toán Structured Clone là gì?

**Structured Clone Algorithm** (*Thuật toán Nhân bản Có cấu trúc*) là thuật toán tiêu chuẩn thuộc đặc tả HTML của WHATWG, tích hợp sẵn trong mọi trình duyệt hiện đại và môi trường runtime (như Node.js, Deno). 

Thuật toán này dùng để **sao chép sâu (deep copy)** và **truyền tải các cấu trúc dữ liệu JavaScript phức tạp** qua các ranh giới cách ly (như lưu xuống ổ đĩa qua [[IndexedDB-Toan-Tap|IndexedDB]], gửi qua `Web Workers`, hoặc chia sẻ giữa các cửa sổ qua `postMessage`).

> [!abstract] Bản chất cốt lõi
> Structured Clone hoạt động như một **bộ chuyển đổi đồ thị sang luồng tuyến tính**: nó duyệt qua đồ thị các đối tượng trong RAM, đánh chỉ mục định danh cho từng thực thể để bảo toàn các mối liên kết (kể cả tham chiếu vòng), sau đó trải phẳng chúng thành một luồng nhị phân 1 chiều kèm theo thẻ định danh kiểu dữ liệu nguyên bản (*built-in type tags*). Dựa vào trình tự luồng và thẻ kiểu này, bộ giải mã sẽ dựng lại một đồ thị mới độc lập hoàn toàn ở đích đến.

---

## 1. Tại sao cần Structured Clone thay vì `JSON.stringify`?

Trước đây, lập trình viên thường dùng mẹo `JSON.parse(JSON.stringify(obj))` để sao chép sâu dữ liệu. Tuy nhiên, JSON được thiết kế chỉ để trao đổi văn bản thuần túy nên gặp nhiều hạn chế nghiêm trọng:

| Tiêu chí | `JSON.stringify()` + `JSON.parse()` | Structured Clone Algorithm |
| :--- | :--- | :--- |
| **Kiểu `Date`** | Bị biến thành chuỗi `string` (mất các hàm xử lý ngày giờ). | Giữ nguyên thực thể `Date`. |
| **Kiểu `RegExp`** | Biến thành object rỗng `{}`. | Giữ nguyên biểu thức chính quy và các cờ (`flags`). |
| **`Map` và `Set`** | Biến thành object rỗng `{}`. | Giữ nguyên cấu trúc và dữ liệu bên trong `Map`, `Set`. |
| **Giá trị đặc biệt** | `NaN`, `Infinity`, `-Infinity` biến thành `null`; thuộc tính `undefined` bị xóa mất. | Giữ nguyên chính xác `NaN`, `Infinity`, `-Infinity`, `undefined`. |
| **Tham chiếu vòng (Circular Reference)** | **Văng lỗi Crash** (`TypeError: Converting circular structure to JSON`). | **Hỗ trợ hoàn hảo**, tái tạo đúng liên kết trỏ về chính nó. |
| **Dữ liệu nhị phân & File** | Không hỗ trợ (`ArrayBuffer`, `Blob`, `File` bị hỏng hoặc thành `{}`). | Hỗ trợ nguyên bản và tối ưu hóa riêng cho file lớn. |

---

## 2. Cơ chế hoạt động bên trong (Kiến trúc 2 pha)

Ở tầng động cơ trình duyệt (như **V8** của Chrome hay **SpiderMonkey** của Firefox), thuật toán được chia thành hai pha độc lập: **Tuần tự hóa (`StructuredSerialize`)** và **Giải tuần tự hóa (`StructuredDeserialize`)**.

```mermaid
graph LR
    A[Đồ thị Object trong RAM] -->|Pha 1: Duyệt DFS & Đánh ID| B[Memory Map <br/> Lưu tham chiếu]
    A -->|Mã hóa nhị phân| C[Luồng Byte tuyến tính <br/> Type Tag + Data]
    B -.->|Ghi ID nếu trùng lặp| C
    C -->|Truyền qua Worker / Lưu IndexedDB| D[Pha 2: Deserializer]
    D -->|Đọc thẻ kiểu & Cấp phát RAM mới| E[Bản sao Đồ thị độc lập]
```

### Pha 1: Tuần tự hóa (`StructuredSerialize`)
1. **Khởi tạo bảng ánh xạ bộ nhớ (Serialization Memory Map):** Trình duyệt tạo một bảng ánh xạ tạm thời dưới dạng `[Địa_chỉ_Object_Gốc -> Số_Thứ_Tự_ID]`.
2. **Duyệt sâu (DFS) & Đánh chỉ mục:**
   * Khi chạm vào một object chưa từng gặp, trình duyệt cấp cho nó một ID tăng dần (`#0`, `#1`, `#2`...) và lưu vào Memory Map.
   * Nếu gặp lại một object đã có trong Memory Map (do hai biến cùng trỏ tới một object con, hoặc do **tham chiếu vòng** A trỏ B, B trỏ A), thuật toán không duyệt tiếp mà chỉ ghi một thẻ tham chiếu `ObjectReference(#ID)`. Nhờ vậy, thuật toán tránh được vòng lặp vô tận.
3. **Trải phẳng & Gắn thẻ ngữ nghĩa (Type Tagging):**
   * Dữ liệu được ghi nối tiếp nhau thành một mảng byte theo cơ chế ngăn xếp (stack-based stream).
   * Trước mỗi giá trị đều có một **Type Tag** (ví dụ: `kDateTag`, `kMapTag`, `kUint8ArrayTag`, `kBeginJSObjectTag`...) để định nghĩa bản chất của vùng byte theo sau.

> [!info]
> • Cách hoạt động thực tế: Nó hoạt động theo luồng sự kiện / ngăn xếp (Stream-based / Stack machine) dựa trên thứ tự duyệt sâu (DFS):
> 	• Ví dụ khi gặp một Object có 2 thuộc tính, luồng nhị phân ghi theo trình tự:
`[Bắt đầu Object #1] → [Key: "name"] → [Value: String "An"] → [Key: "birth"] → [Value: Date 17000000] → [Kết thúc Object #1 (có 2 cặp)].`
> 	• Khi đọc lại từ trái sang phải, bộ giải tuần tự hóa tự khắc biết thuộc tính nào nằm bên trong object nào mà không cần lưu đường dẫn vị trí rườm rà.

### Pha 2: Giải tuần tự hóa (`StructuredDeserialize`)
1. Bộ giải mã đọc luồng byte từ trái sang phải như một máy trạng thái (state machine).
2. Dựa vào **Type Tag**, trình duyệt gọi đúng hàm khởi tạo nguyên bản của JavaScript (`new Date()`, `new Map()`, `new ArrayBuffer()`...) trong vùng nhớ mới (Heap mới) và lưu vào một mảng `Deserialization Memory Map` theo đúng thứ tự ID.
3. Khi gặp thẻ `ObjectReference(#ID)`, nó lập tức lấy con trỏ của object đã tạo ở bước trước để nối lại đúng cấu trúc quan hệ cha–con và tham chiếu vòng như bản gốc.

> [!tip] Tối ưu hóa đặc biệt cho `Blob` và `File`
> Khi lưu một tệp `File` hoặc `Blob` dung lượng lớn (ví dụ video 500 MB) vào IndexedDB, thuật toán **không nhồi 500 MB dữ liệu này vào luồng byte tuần tự hóa**. Thay vào đó, trình duyệt lưu tệp nhị phân thành một file vật lý riêng trên ổ đĩa và chỉ ghi một **con trỏ tham chiếu** vào luồng byte, giúp tránh tràn bộ nhớ RAM.

---

## 3. Danh sách kiểu dữ liệu hỗ trợ và từ chối

### Các kiểu được hỗ trợ (Clone thành công)
* **Kiểu nguyên thủy:** `Boolean`, `Number`, `BigInt`, `String`, `undefined`, `null`.
* **Đối tượng bao bọc nguyên thủy:** `Boolean`, `Number`, `BigInt`, `String` objects.
* **Cấu trúc tập hợp:** `Object` thuần (`{}`), `Array`, `Map`, `Set`.
* **Kiểu ngày giờ & Chuỗi mẫu:** `Date`, `RegExp`.
* **Dữ liệu nhị phân (Buffers & Views):** `ArrayBuffer`, `SharedArrayBuffer` *(yêu cầu ngữ cảnh bảo mật COOP/COEP)*, `DataView`, và toàn bộ `TypedArray` (`Int8Array`, `Uint8Array`, `Float64Array`...).
* **Tệp & Đồ họa:** `Blob`, `File`, `FileList`, `ImageData`, `ImageBitmap`, `OffscreenCanvas`, `VideoFrame`.
* **Đối tượng Lỗi (Errors):** `Error`, `EvalError`, `RangeError`, `ReferenceError`, `SyntaxError`, `TypeError`, `URIError`, `DOMException`.

### Các kiểu KHÔNG được hỗ trợ (Văng lỗi `DataCloneError`)
Nếu dữ liệu chứa bất kỳ thành phần nào dưới đây, trình duyệt sẽ ngắt quá trình và ném ra ngoại lệ `DOMException: DataCloneError`:
* **Hàm (`Function`):** Cả hàm thông thường, arrow function lẫn method bên trong object/class.
* **Nút giao diện (`DOM Nodes`):** Các phần tử HTML như `document.body`, `<div>` (vì chúng gắn chặt với cây hiển thị của một trang web cụ thể).
* **Kiểu `Symbol`:** Cả khi làm giá trị lẫn khi làm khóa (key) của object.
* **Các đối tượng gắn với ngữ cảnh thực thi:** `Promise`, `WeakMap`, `WeakSet`, `Proxy`, `WeakRef`.

### Các chi tiết bị lược bỏ âm thầm (Không báo lỗi nhưng bị mất)
* **Prototype Chain (Chuỗi nguyên mẫu):** Nếu bạn clone một thực thể của class tự định nghĩa (`const user = new User()`), bản sao thu được sẽ mất liên kết tới `User.prototype` và trở thành một `Object` thuần túy (`userCopy instanceof User === false`), đồng thời mất toàn bộ phương thức của class.
* **Property Descriptors:** Các thuộc tính đặc biệt như `getters`, `setters`, hoặc cờ khóa ghi (`writable: false`, `enumerable: false`) sẽ bị chuyển thành thuộc tính dữ liệu thông thường có thể ghi/đọc mặc định.

---

## 4. Các API sử dụng Structured Clone

1. **Hàm toàn cục `structuredClone(value, options)`:** Được chuẩn hóa từ năm 2022, cho phép lập trình viên gọi trực tiếp để deep-copy biến trong JavaScript mà không cần thủ thuật bên ngoài.
2. **IndexedDB:** Dùng khi gọi `store.add()` / `store.put()` (Serialize xuống ổ cứng) và `store.get()` (Deserialize lên RAM).
3. **Web Workers & `postMessage()`:** Dùng để gửi dữ liệu giữa Main Thread và Worker, hoặc giữa các `<iframe>`, cửa sổ bật lên (`window.open`), `BroadcastChannel`, và `MessageChannel`.
4. **History API & Notifications API:** Dùng khi lưu trạng thái trang (`history.pushState(state, ...)`) hoặc đính kèm dữ liệu vào thông báo đẩy (`Notification.data`).

---

## 5. Ví dụ thực tế & Transferable Objects

### Ví dụ 1: Sao chép sâu giữ nguyên kiểu và tham chiếu vòng
```javascript
const original = {
  id: 101,
  createdAt: new Date("2026-11-19T13:00:00Z"),
  permissions: new Set(["read", "write"]),
  rawBytes: new Uint8Array(),
};

// Tạo tham chiếu vòng (Circular Reference)
original.self = original;

// Thực hiện Structured Clone
const cloned = structuredClone(original);

console.log(cloned !== original);                 // true (Vùng nhớ độc lập)
console.log(cloned.createdAt instanceof Date);    // true
console.log(cloned.permissions instanceof Set);   // true
console.log(cloned.self === cloned);              // true (Giữ nguyên vòng tham chiếu mới)
```

### Ví dụ 2: Kết hợp Transferable Objects (Chuyển quyền sở hữu không sao chép)
Với dữ liệu nhị phân khổng lồ (như `ArrayBuffer` 100 MB), việc sao chép tốn thời gian và nhân đôi lượng RAM tiêu thụ. Structured Clone hỗ trợ tham số `transfer` để **chuyển giao trực tiếp quyền sở hữu vùng nhớ** sang bản sao (bản gốc sẽ bị ngắt kết nối / *detached*):

```javascript
const hugeBuffer = new Uint8Array(1024 * 1024 * 100).buffer; // 100 MB

// Chuyển quyền sở hữu hugeBuffer thay vì nhân bản
const transferred = structuredClone(
  { data: hugeBuffer },
  { transfer: [hugeBuffer] }
);

console.log(hugeBuffer.byteLength);       // 0 (Vùng nhớ gốc đã bị giải phóng/chuyển đi)
console.log(transferred.data.byteLength); // 104857600 (100 MB nằm gọn ở bản mới)
```

---

## 6. Tài liệu chính thức để tham khảo mở rộng

* **WHATWG HTML Living Standard (Đặc tả gốc của thuật toán):** [Safe passing of structured data — StructuredSerialize & StructuredDeserialize](https://html.spec.whatwg.org/multipage/structured-data.html)
* **MDN Web Docs (Tổng quan & Danh sách kiểu hỗ trợ):** [The structured clone algorithm](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Structured_clone_algorithm)
* **MDN Web Docs (Tài liệu hàm API toàn cục):** [Window: structuredClone() global function](https://developer.mozilla.org/en-US/docs/Web/API/Window/structuredClone)
* **MDN Web Docs (Cơ chế chuyển giao bộ nhớ):** [Transferable objects](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Transferable_objects)
* **web.dev (Phân tích hiệu năng & Ứng dụng thực tế):** [Deep-copying in JavaScript using structuredClone](https://web.dev/articles/structured-clone)
