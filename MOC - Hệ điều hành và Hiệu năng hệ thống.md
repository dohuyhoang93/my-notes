---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type': schema:CollectionPage
identifier: '20261223151102'
name: MOC - Hệ điều hành và Hiệu năng hệ thống
description: 'Bản đồ nội dung cho cụm hệ điều hành và hiệu năng hệ thống: Linux kernel, scheduler
  (CFS), cgroup và container; kiến trúc máy tính, bộ đệm vòng và Disruptor; mạng, kiểm soát
  luồng và thiết kế hướng dữ liệu.'
about:
- Operating System
- Linux Kernel
- Scheduler
- CFS
- Cgroup
- Container
- Computer Architecture
- NUMA
- Performance Engineering
- Ring Buffer
- Flow Control
- Network Programming
hasPart:
- '[[Operating System]]'
- '[[Linux Kernel]]'
- '[[Scheduler]]'
- '[[CFS]]'
- '[[Nice Value]]'
- '[[vruntime]]'
- '[[Cgroup]]'
- '[[Resource Limit]]'
- '[[systemd]]'
- '[[NUMA]]'
- '[[Container]]'
- '[[Docker]]'
- '[[Computer Architecture]]'
- '[[Performance Engineering]]'
- '[[Data-Oriented Design]]'
- '[[Disruptor]]'
- '[[Ring Buffer]]'
- '[[Bounded Buffer]]'
- '[[Network Programming]]'
- '[[HTTP Server]]'
- '[[WebSocket]]'
- '[[gRPC]]'
- '[[Flow Control]]'
- '[[TCP Flow Control]]'
dateCreated: '2026-12-23T15:11:00+07:00'
dateModified: '2026-12-23T15:11:00+07:00'
inLanguage: vi
keywords: &id001
- operating-system
- performance
- moc
- linux
- networking
tags: *id001
creativeWorkStatus: growing
---

# MOC - Hệ điều hành và Hiệu năng hệ thống

> [!abstract] Vì sao có MOC này
> Hiệu năng của phần mềm cuối cùng bị chặn bởi ba thứ nằm dưới nó: *CPU được chia cho ai và khi nào* (scheduler), *bộ nhớ nằm ở đâu so với lõi đang chạy* (kiến trúc máy tính, NUMA, thiết kế hướng dữ liệu) và *dữ liệu chảy qua các hàng đợi và đường mạng nhanh đến đâu* (bộ đệm vòng, kiểm soát luồng). Cụm này gom các khái niệm đó ở một chỗ; cô lập tài nguyên (cgroup, container) là cách hệ điều hành ép các tiến trình chia sẻ ba thứ trên một cách có kiểm soát.

## 1. Khái niệm nền (Lớp 1)

### 1a. Hệ điều hành và Linux

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Operating System]] | Phần mềm hệ thống quản lý tài nguyên máy tính (CPU, memory, storage, I/O) và cung cấp dịch vụ cho ứng dụng: process… | seed |
| [[Linux Kernel]] | Kernel monolithic (Linux): process management, memory management, VFS, network stack, device drivers, scheduler… | seed |
| [[Scheduler]] | Hệ thống điều độ thread/process/goroutine lên CPU core: CFS (Linux), work-stealing (Go), preemptive (Erlang BEAM)… | seed |
| [[CFS]] | Completely Fair Scheduler (Linux): red-black tree (vruntime), time-slice dynamic, nice value (-20..19), cgroup… | seed |
| [[Nice Value]] | Độ ưu tiên user-space cho process (-20 cao nhất, 19 thấp nhất): ảnh hưởng weight trong CFS, nice value thấp = nhiều… | seed |
| [[vruntime]] | Virtual runtime trong CFS (Completely Fair Scheduler): đo lường CPU time đã tiêu thụ của task, weight dựa trên nice… | seed |
| [[Cgroup]] | Control Groups (Linux): tổ chức process vào nhóm phân cấp, giới hạn tài nguyên (CPU, memory, I/O, network)… | seed |
| [[Resource Limit]] | Giới hạn tài nguyên cho process/container: ulimit (RLIMIT_CPU, RLIMIT_AS, RLIMIT_NOFILE), cgroup quota, Kubernetes… | seed |
| [[systemd]] | Init system và service manager cho Linux: unit files, dependency management, socket activation, timer, journal… | seed |
| [[NUMA]] | Non-Uniform Memory Access: kiến trúc multi-socket mà mỗi CPU có local memory, truy cập remote memory chậm hơn | seed |
| [[Container]] | Containerization: lightweight virtualization dùng OS-level virtualization (namespaces, cgroups) | seed |
| [[Docker]] | Platform containerization phổ biến nhất: Docker Engine, Dockerfile, Docker Hub, Docker Compose | seed |

### 1b. Kiến trúc máy tính và hiệu năng

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Computer Architecture]] | Kiến trúc máy tính: ISA (x86, ARM, RISC-V), pipeline, cache hierarchy, branch prediction, out-of-order execution… | seed |
| [[Performance Engineering]] | Kỷ luật kỹ thuật tập trung vào việc thiết kế, đo lường, và tối ưu hiệu năng hệ thống phần mềm: latency, throughput… | seed |
| [[Data-Oriented Design]] | Phong cách lập trình ưu tiên bố cục dữ liệu (data layout) và truy cập bộ nhớ (memory access pattern) thay vì hướng… | growing |
| [[Disruptor]] | High-performance inter-thread messaging library (LMAX): ring buffer + sequence barriers + batching + cache-line… | seed |
| [[Ring Buffer]] | Cấu trúc dữ liệu circular buffer (circular queue) với con trỏ head/tail, fixed-size array | seed |
| [[Bounded Buffer]] | Cấu trúc dữ liệu (circular buffer / ring buffer) với dung lượng cố định, hỗ trợ blocking producer khi full và… | seed |

### 1c. Mạng và kiểm soát luồng

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Network Programming]] | Lập trình ứng dụng giao tiếp qua mạng: socket API (TCP/UDP), HTTP, WebSocket, gRPC, async I/O (epoll/kqueue/IOCP)… | seed |
| [[HTTP Server]] | Server xử lý HTTP request: net/http (Go), Express (Node.js), Spring Boot (Java), FastAPI (Python), nginx, Apache | seed |
| [[WebSocket]] | Protocol full-duplex communication over single TCP connection (RFC 6455): handshake HTTP upgrade, frame-based… | seed |
| [[gRPC]] | High-performance RPC framework (Google): HTTP/2 transport, Protocol Buffers serialization, code generation, streaming… | seed |
| [[Flow Control]] | Tổng thể các kỹ thuật điều tiết tốc độ truyền dữ liệu giữa sender và receiver: stop-and-wait, sliding window… | seed |
| [[TCP Flow Control]] | Cơ chế trong TCP ngăn sender gửi quá nhanh so với receiver xử lý: Sliding Window, Receiver Window (rwnd), Congestion… | seed |

## 3. Đường đọc gợi ý

1. **Hệ điều hành và lập lịch:** [[Operating System]] → [[Linux Kernel]] → [[Scheduler]] → [[CFS]] → [[vruntime]] → [[Nice Value]].
2. **Cô lập tài nguyên:** [[Cgroup]] → [[Resource Limit]] → [[Container]] → [[Docker]] → [[systemd]].
3. **Bộ nhớ và phần cứng:** [[Computer Architecture]] → [[NUMA]] → [[Data-Oriented Design]] → [[Performance Engineering]].
4. **Bộ đệm và luồng dữ liệu:** [[Bounded Buffer]] → [[Ring Buffer]] → [[Disruptor]] → [[Flow Control]] → [[TCP Flow Control]].
5. **Mạng:** [[Network Programming]] → [[HTTP Server]] → [[WebSocket]] → [[gRPC]].

## 4. Khoảng trống cần lấp

- [ ] Viết sâu 23 note còn là khung (thân bài còn `[Cần bổ sung]`, phần lớn `seed`) theo chuẩn §3.5 của AGENTS.md; ưu tiên note được nhiều note khác nhắc tới.
- [ ] **Lock-free** — được 4 note nhắc tới nhưng chưa có note riêng: [[Disruptor]], [[Race Condition]], [[Ring Buffer]], [[Shared Memory]].
- [ ] **SIMD** — được 4 note nhắc tới nhưng chưa có note riêng: [[Computer Architecture]], [[Data-Oriented Design]], [[Parallelism]], [[Performance Engineering]].
- [ ] **HTTP/2** — được 3 note nhắc tới nhưng chưa có note riêng: [[Network Programming]], [[WebSocket]], [[gRPC]].
- [ ] **Namespace** — được 3 note nhắc tới nhưng chưa có note riêng: [[Container]], [[Docker]], [[Module]].
- [ ] **Branchless Programming** — được 2 note nhắc tới nhưng chưa có note riêng: [[Data-Oriented Design]], [[Performance Engineering]].
- [ ] **Cache-Friendly** — được 2 note nhắc tới nhưng chưa có note riêng: [[Data-Oriented Design]], [[Performance Engineering]].
- [ ] **Congestion Control** — được 2 note nhắc tới nhưng chưa có note riêng: [[Flow Control]], [[TCP Flow Control]].
- [ ] **Structure of Arrays** — được 2 note nhắc tới nhưng chưa có note riêng: [[Data-Oriented Design]], [[Performance Engineering]].
- [ ] **TLS** — được 2 note nhắc tới nhưng chưa có note riêng: [[HTTP Server]], [[Network Programming]].
- [ ] **Virtual Memory** — được 2 note nhắc tới nhưng chưa có note riêng: [[Linux Kernel]], [[Operating System]].

> [!note]- Tham chiếu tiến chỉ nhắc một lần hoặc là tên riêng/công nghệ (58)
> Các tên dưới đây từng là link `[[...]]` trỏ vào chỗ trống; đã chuyển thành văn bản thường để không còn link gãy. Theo AGENTS.md §12.2, tên riêng và ví dụ không tự thành khái niệm Lớp 1; chỉ lập note khi đủ căn cứ.
>
> Arena Allocator; Array of Structures; Async I/O; Branch Prediction; CPU; CPU Affinity; Cache; Circular Queue; Device Driver; Docker Compose; Dockerfile; Fair Scheduling; File System; Go net/http; HTTP; ISA; Init System; Journal; Kubernetes; Kubernetes Quota; LMAX; LMAX Disruptor; Load Balancer; Local Memory; Low Latency; Mechanical Sympathy; Memory Allocation; Memory Hierarchy; Middleware; Namespaces; OOM Killer; Object Pooling; Pipeline; Prefetch; Priority; Protocol Buffers; REST; Rate Limiting; Real-time Communication; Red-Black Tree; Registry; Remote Memory; Reverse Proxy; Server-Sent Events; Service; Service Mesh; Sliding Window; Socket Activation; System Call; TCP; TCP/UDP; VFS; WebRTC; eBPF; numactl; podman; renice; ulimit.

## Related

* * [[MOC - Lập trình đồng thời và Mô hình Actor]] — scheduler của Go và BEAM, work stealing, backpressure ở tầng ứng dụng.
* * [[MOC - Thiết kế phần mềm và Lập trình hướng đối tượng]] — thiết kế phần mềm; `Data-Oriented Design` là đối trọng của thiết kế hướng đối tượng.
* * [[MOC - Nền tảng hình thức và Phân tích chương trình]] — phân tích chương trình; `Data-Oriented Design` cũng được xếp ở đây.
* * [[00 - Knowledge Dashboard]] — bảng điều khiển toàn vault.
