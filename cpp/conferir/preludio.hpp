// O que os exemplos da apostila usam, já incluído, e o que o conferidor precisa para ver os resultados.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <functional>
#include <iomanip>
#include <iostream>
#include <limits>
#include <map>
#include <memory>
#include <numeric>
#include <optional>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <typeinfo>
#include <unordered_map>
#include <utility>
#include <vector>

#include <cxxabi.h>
#include <unistd.h>

namespace conferir {

inline std::ostringstream tela;
inline std::istringstream teclado;
inline std::streambuf* saida_de_verdade = nullptr;

#ifdef CONFERIR_STDOUT
// O std::print não passa pelo cout: a saída padrão vira um arquivo, e as anotações vão para a de verdade.
inline std::FILE* tela_do_c = nullptr;
inline int saida_do_c = -1;
#endif

inline void inicio(const char* digitado) {
#ifdef CONFERIR_STDOUT
    saida_do_c = dup(1);
    tela_do_c = std::tmpfile();
    dup2(fileno(tela_do_c), 1);
#endif
    saida_de_verdade = std::cout.rdbuf(tela.rdbuf());
    teclado.str(digitado);
    std::cin.rdbuf(teclado.rdbuf());
}

inline std::string entre(char aspas, const std::string& s) {
    std::string r(1, aspas);
    for (char c : s) {
        if (c == '\n') r += "\\n";
        else if (c == '\t') r += "\\t";
        else if (c == '\0') r += "\\0";
        else if (c == aspas || c == '\\') r += std::string("\\") + c;
        else r += c;
    }
    return r + aspas;
}

template <typename T>
concept Colecao = requires(const T& t) { t.begin(); t.end(); };

inline std::string mostrar(const std::string& s) { return entre('"', s); }
inline std::string mostrar(const char* s) { return entre('"', s); }

template <typename T> std::string mostrar(const T& v);
template <typename A, typename B> std::string mostrar(const std::pair<A, B>& p) { return "{" + mostrar(p.first) + ", " + mostrar(p.second) + "}"; }
template <typename T> std::string mostrar(const std::optional<T>& o) { return o ? mostrar(*o) : "std::nullopt"; }

/** O valor, escrito como no código. */
template <typename T> std::string mostrar(const T& v) {
    if constexpr (std::is_same_v<T, bool>) return v ? "true" : "false";
    else if constexpr (std::is_same_v<T, char>) return entre('\'', std::string(1, v));
    else if constexpr (std::is_null_pointer_v<T>) return "nullptr";
    else if constexpr (std::is_pointer_v<T>) return v == nullptr ? "nullptr" : "um endereço";
    else if constexpr (Colecao<T>) {
        std::string r = "{";
        for (const auto& item : v) r += (r == "{" ? "" : ", ") + mostrar(item);
        return r + "}";
    } else {
        std::ostringstream o;
        o << v;
        return o.str();
    }
}

inline std::string mostrar(std::string_view s) { return entre('"', std::string(s)); }

inline void anotar(int id, const std::string& texto) {
#ifdef CONFERIR_STDOUT
    std::string tudo = '\x01' + std::to_string(id) + '\x02' + texto + '\x03';
    if (write(saida_do_c, tudo.data(), tudo.size()) < 0) std::abort();
    return;
#endif
    std::ostream(saida_de_verdade) << '\x01' << id << '\x02' << texto << '\x03' << std::flush;
}

/** O que saiu na tela desde a última vez. */
inline void saida(int id) {
    std::string do_c;
#ifdef CONFERIR_STDOUT
    std::fflush(stdout);
    std::rewind(tela_do_c);
    for (int c; (c = std::fgetc(tela_do_c)) != EOF;) do_c += static_cast<char>(c);
    if (ftruncate(fileno(tela_do_c), 0) != 0) std::abort();
    std::rewind(tela_do_c);
    lseek(1, 0, SEEK_SET);
#endif
    anotar(id, tela.str() + do_c);
    tela.str("");
}

template <typename F> std::string nome_do_erro(F f) {
    try {
        f();
    } catch (const std::exception& e) {
        return abi::__cxa_demangle(typeid(e).name(), nullptr, nullptr, nullptr);
    }
    return "nenhuma exceção";
}

template <typename F> void valor(int id, F f) {
    std::string r;
    std::string erro = nome_do_erro([&] { r = f(); });
    anotar(id, erro == "nenhuma exceção" ? r : erro);
}

template <typename F> void tenta(int id, F f) { anotar(id, nome_do_erro(f)); }

}  // namespace conferir

#define VALOR(id, ...) conferir::valor(id, [&]() -> std::string { return conferir::mostrar(__VA_ARGS__); });
#define TENTA(id, ...) conferir::tenta(id, [&] { __VA_ARGS__ });
