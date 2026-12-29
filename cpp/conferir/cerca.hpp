// Só para as linhas marcadas como indefinidas: cada new ganha páginas próprias da memória, que somem no delete.
// Assim, usar algo já devolvido derruba o programa na hora, em vez de às vezes parecer que funcionou.
#include <sys/mman.h>

inline std::size_t conferir_paginas(std::size_t bytes) { return (bytes + 16 + 4095) / 4096 * 4096; }

void* operator new(std::size_t bytes) {
    void* p = mmap(nullptr, conferir_paginas(bytes), PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    *static_cast<std::size_t*>(p) = bytes;
    return static_cast<char*>(p) + 16;
}

void operator delete(void* p) noexcept {
    if (p == nullptr) return;
    void* inicio = static_cast<char*>(p) - 16;
    munmap(inicio, conferir_paginas(*static_cast<std::size_t*>(inicio)));
}

void operator delete(void* p, std::size_t) noexcept { operator delete(p); }
