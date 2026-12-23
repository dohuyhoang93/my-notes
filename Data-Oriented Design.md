---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222212000'
name: Data-Oriented Design
skos:prefLabel: Data-Oriented Design
skos:altLabel:
- DOD
- Thiết kế hướng dữ liệu
- Data-driven design
skos:definition: 'Phong cách lập trình ưu tiên **bố cục dữ liệu (data layout)** và
  **truy cập bộ nhớ (memory access pattern)** thay vì hướng đối tượng (OOP). Nguyên
  tắc: **Data là thứ quan trọng nhất** — code phục vụ data. Kỹ thuật: **Structure
  of Arrays (SoA)** thay vì Array of Structures (AoS), **cache-friendly**, **SIMD/vectorization**,
  **prefetch**, **branchless**, **object pooling**, **arena allocator**. Dùng cho
  high-performance: game engine, physics, simulation, database, HPC.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Programming]]'
- '[[Abstraction]]'
skos.narrower: []
skos.related:
- '[[Lập trình hướng đối tượng]]'
- '[[Cache-Friendly]]'
- '[[SIMD]]'
- '[[Structure of Arrays]]'
- '[[Array of Structures]]'
- '[[Object Pooling]]'
- '[[Arena Allocator]]'
- '[[Branchless Programming]]'
- '[[Prefetch]]'
- '[[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]'
dateCreated: '2026-12-22T21:20:00+07:00'
dateModified: '2026-12-22T21:20:00+07:00'
inLanguage: vi
keywords:
- data-oriented-design
- dod
- soa
- aos
- cache-friendly
- simd
- vectorization
- prefetch
- branchless
- object-pooling
- arena-allocator
- performance
tags:
- data-oriented-design
- dod
- soa
- aos
- cache-friendly
- simd
- vectorization
- prefetch
- branchless
- object-pooling
- arena-allocator
- performance
creativeWorkStatus: growing
---



# Data-Oriented Design (DOD)

## Định nghĩa cốt lõi (Definition)

**Data-Oriented Design (DOD)** là phương pháp lập trình placing **data layout** và **memory access pattern** ở trung tâm — **code phục vụ data**, ngược với OOP (data phụ thuộc code).

> *"Where there is data, there is structure. Where there is structure, there is opportunity for optimization."* — Mike Acton

Nguyên tắc cốt lõi:
1. **Data là king** — hiểu data trước, code sau.
2. **Transform data** — input → transform → output (pipeline).
3. **Memory hierarchy** — L1/L2/L3 cache, RAM, disk — optimize cho locality.
4. **Batch processing** — xử lý nhiều item cùng lúc (SIMD, prefetch).

## Trực giác & ẩn dụ

**Dọn nhà (OOP) vs Dọn kho (DOD):**
- **OOP:** Mỗi đồ vật (object) tự lo gói gọn chính mình (encapsulation) — nhưng đồ vật rải rác khắp nhà → đi lại nhiều, cache miss.
- **DOD:** Gom tất cả đồ cùng loại vào một nơi (SoA: tất cả quần ở một ngăn, tất cả áo ở một ngăn) — lấy đồ nhanh, dòng chảy mượt.

## Giải trừu tượng: 5 kỹ thuật cốt lõi

### 1. Structure of Arrays (SoA) vs Array of Structures (AoS)

```cpp
// AoS (OOP style) - Cache unfriendly
struct Particle {
    float x, y, z;      // Position
    float vx, vy, vz;   // Velocity
    float mass;         // Mass
    float life;         // Lifetime
};
Particle particles[100000];  // Stride = sizeof(Particle) = 40 bytes
// Update position: loop → load 40 bytes, chỉ dùng 12 bytes (x,y,z) → 70% bandwidth wasted

// SoA (DOD) - Cache friendly
struct ParticleSystem {
    float* x = new float[100000];
    float* y = new float[100000];
    float* z = new float[100000];
    float* vx = new float[100000];
    float* vy = new float[100000];
    float* vz = new float[100000];
    float* mass = new float[100000];
    float* life = new float[100000];
    int count = 100000;
};
// Update position: loop → load x,y,z contiguous (12 bytes/particle) → 100% bandwidth used
// SIMD: process 4/8 particle cùng lúc (AVX/SSE)
```

### 2. Cache-Friendly Layout
```cpp
// Hot data together, cold data separate
struct Entity {
    // Hot: updated every frame
    Transform transform;      // 48 bytes
    Velocity velocity;        // 16 bytes
    // Cold: rarely accessed
    EntityMetadata* meta;     // Pointer to cold data (name, description, script)
};

// Memory layout:
// [Transform][Velocity][Transform][Velocity]... (hot array)
// [Metadata][Metadata]... (cold array, separate allocation)
```

### 3. SIMD / Vectorization
```cpp
// Scalar (AoS)
for (int i = 0; i < n; ++i) {
    particles[i].x += particles[i].vx * dt;
}

// Vectorized (SoA + AVX2)
for (int i = 0; i < n; i += 8) {
    __m256 x = _mm256_load_ps(&x[i]);
    __m256 vx = _mm256_load_ps(&vx[i]);
    __m256 dt_vec = _mm256_set1_ps(dt);
    x = _mm256_fmadd_ps(vx, dt_vec, x);  // x += vx * dt (8 particles/lần)
    _mm256_store_ps(&x[i], x);
}
// 8x throughput, same memory bandwidth
```

### 4. Branchless Programming
```cpp
// Branchy: mispredict penalty ~15-20 cycles
if (particle.life > 0) { particle.life -= dt; }

// Branchless: no branch, use mask
float alive = (particle.life > 0) ? 1.0f : 0.0f;
particle.life -= dt * alive;
// Or SIMD:
__m256 life = _mm256_load_ps(&life[i]);
__m256 mask = _mm256_cmp_ps(life, _mm256_setzero_ps(), _CMP_GT_OS);
life = _mm256_sub_ps(life, _mm256_and_ps(_mm256_set1_ps(dt), mask));
_mm256_store_ps(&life[i], life);
```

### 5. Object Pooling & Arena Allocator
```cpp
// Object Pool: reuse memory, avoid allocation overhead
class ParticlePool {
    std::vector<Particle> pool;
    std::vector<int> free_list;
public:
    Particle* allocate() {
        if (free_list.empty()) pool.emplace_back();
        int idx = free_list.back(); free_list.pop_back();
        return &pool[idx];
    }
    void deallocate(Particle* p) { free_list.push_back(p - pool.data()); }
};

// Arena Allocator: bump pointer, bulk free
class Arena {
    char* buffer;
    size_t offset, capacity;
public:
    void* alloc(size_t size, size_t align) {
        size_t aligned = (offset + align - 1) & ~(align - 1);
        void* ptr = buffer + aligned;
        offset = aligned + size;
        return ptr;
    }
    void reset() { offset = 0; }  // Bulk free all
};
```

## So sánh: DOD vs OOP

| Tiêu chí | OOP (AoS) | DOD (SoA) |
|---|---|---|
| **Tư duy** | Object = state + behavior | Data = raw material, transform pipeline |
| **Encapsulation** | Private field, method | Public data, separate transform function |
| **Memory layout** | Interleaved (stride lớn) | Contiguous per field (stride nhỏ) |
| **Cache efficiency** | Thấp (70%+ bandwidth wasted) | Cao (near 100% bandwidth used) |
| **SIMD** | Khó (stride không đều) | Dễ (contiguous, aligned) |
| **Parallelism** | Khó (shared mutable state) | Dễ (data independence) |
| **Maintainability** | Cao (domain model) | Thấp (data-oriented, functional style) |
| **Use case** | Business logic, UI, low-frequency | Game, physics, simulation, DB, HPC |

## Ví dụ: Physics Engine (1M particles)

```cpp
// DOD: 1M particles @ 60 FPS
struct ParticleSystem {
    // SoA layout
    float *x, *y, *z;        // Position
    float *vx, *vy, *vz;     // Velocity
    float *ax, *ay, *az;     // Acceleration
    float *mass, *inv_mass;  // Mass
    float *radius;           // Collision radius
    int count;
    int capacity;
};

void integrate(ParticleSystem* sys, float dt) {
    // SIMD: 8 particles per instruction (AVX2)
    for (int i = 0; i < sys->count; i += 8) {
        __m256 vx = _mm256_load_ps(sys->vx + i);
        __m256 vy = _mm256_load_ps(sys->vy + i);
        __m256 vz = _mm256_load_ps(sys->vz + i);
        __m256 ax = _mm256_load_ps(sys->ax + i);
        __m256 ay = _mm256_load_ps(sys->ay + i);
        __m256 az = _mm256_load_ps(sys->az + i);
        __m256 dt_vec = _mm256_set1_ps(dt);

        vx = _mm256_fmadd_ps(ax, dt_vec, vx);
        vy = _mm256_fmadd_ps(ay, dt_vec, vy);
        vz = _mm256_fmadd_ps(az, dt_vec, vz);

        __m256 x = _mm256_load_ps(sys->x + i);
        __m256 y = _mm256_load_ps(sys->y + i);
        __m256 z = _mm256_load_ps(sys->z + i);

        x = _mm256_fmadd_ps(vx, dt_vec, x);
        y = _mm256_fmadd_ps(vy, dt_vec, y);
        z = _mm256_fmadd_ps(vz, dt_vec, z);

        _mm256_store_ps(sys->vx + i, vx);
        _mm256_store_ps(sys->vy + i, vy);
        _mm256_store_ps(sys->vz + i, vz);
        _mm256_store_ps(sys->x + i, x);
        _mm256_store_ps(sys->y + i, y);
        _mm256_store_ps(sys->z + i, z);
    }
}
```

## Ứng dụng trong vault & thực tế

- **Trong vault:** related `Lập trình hướng đối tượng`, `Cache-Friendly`, `SIMD`, `Structure of Arrays`, `Array of Structures`, `Object Pooling`, `Arena Allocator`, `Branchless Programming`, `Prefetch`, `Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **Game Engine:** Unity DOTS/ECS, Unreal Niagara, Frostbite, Doom Eternal.
  - **Physics:** PhysX, Havok, Box2D, Jolt Physics.
  - **Database:** Columnar storage (Parquet, Arrow), Vectorized query (ClickHouse, DuckDB).
  - **ML/HPC:** NumPy/Pandas (vectorized), TensorFlow/PyTorch (tensor ops), BLAS/LAPACK.
  - **Graphics:** GPU compute shader (inherently SoA), Nanite (Unreal 5).

## Sai lầm thường gặp & câu hỏi tự kiểm

- **DOD = không OOP.** DOD và OOP có thể coexist: OOP cho high-level architecture, DOD cho hot path (physics, rendering, simulation).
- **SoA luôn nhanh hơn.** Chỉ nhanh khi **memory-bound** (cache miss dominant). Compute-bound hoặc small dataset → overhead SoA không đáng.
- **DOD = viết C/C++.** Có thể apply trong Rust (struct of arrays), C# (Unity DOTS), Java (Valhalla/Project Panama), thậm chí Go (slice of struct → struct of slices).
- **Branchless luôn nhanh.** Chỉ khi branch prediction fail rate cao (> 20%). Branch predictable → branch tốt hơn (speculative execution).
- **Câu hỏi tự kiểm:** (1) Hot path này memory-bound hay compute-bound? (2) Data layout có cache-friendly không? (3) Có thể vectorize (SIMD) không? (4) Allocation pattern có gây fragmentation/GC pressure không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Programming]], [[Performance Engineering]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Lập trình hướng đối tượng]]
  - [[Cache-Friendly]]
  - [[SIMD]]
  - [[Structure of Arrays]]
  - [[Array of Structures]]
  - [[Object Pooling]]
  - [[Arena Allocator]]
  - [[Branchless Programming]]
  - [[Prefetch]]
  - [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]

## Liên kết trong vault

- [[Lập trình hướng đối tượng]]
- [[Cache-Friendly]]
- [[SIMD]]
- [[Structure of Arrays]]
- [[Array of Structures]]
- [[Object Pooling]]
- [[Arena Allocator]]
- [[Branchless Programming]]
- [[Prefetch]]
- [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Mike Acton, *Data-Oriented Design* (CppCon 2014).
- Richard Fabian, *Data-Oriented Design* (book).
- Unity DOTS/ECS Documentation.
- ClickHouse / DuckDB Architecture.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
