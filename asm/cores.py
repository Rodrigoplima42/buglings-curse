"""As cores da apostila de Assembly x64, tiradas do logo do asmlings."""

TINTA, CASCA, PELE, BRILHO = "#140E18", "#2F2636", "#4B3F52", "#8A7A95"
FUNDO, FUNDO_E, FUNDO_C = "#D8402F", "#9C2619", "#FBE0DA"
OLHO, PUPILA = "#FF4B33", "#2B1B12"
PINCA, PINCA_E = "#FFE2A8", "#E0A94E"
OURO, OURO_E, OURO_C = "#FFD166", "#A86F0A", "#FFF1CC"
AZUL, AZUL_E, AZUL_C = "#A8D5F0", "#2A6F99", "#E1F1FA"
LILAS, LILAS_E, LILAS_C = "#D9CDE2", "#5E4E69", "#F3EEF6"
FOLHA, FOLHA_E, FOLHA_C = "#BFE08F", "#4F7F2A", "#E9F5D8"
TERRA, TERRA_E, TERRA_C = "#C99A6B", "#80542B", "#F5E4CF"
VERDE, VERDE_C = "#2B7A3E", "#D5F0D2"
CINZA, CINZA_E, CINZA_C = "#C9D1D9", "#6B7887", "#EFF2F5"

# O papel de cada uma nas peças de base/assembly.py.
VALOR, VALOR_E, VALOR_C = FOLHA, FOLHA_E, FOLHA_C  # um valor é um pedaço de folha
REG, REG_E, REG_C = LILAS, LILAS_E, LILAS_C  # um registrador é uma câmara do formigueiro
VIVO, VIVO_E, VIVO_C = FUNDO, FUNDO_E, FUNDO_C  # o que muda ou está em destaque

# E nas de base/traco.py.
BORDA = "#D8CCDD"
DESTAQUE, DESTAQUE_E = OURO_C, OURO_E
MAQUINA, MAQUINA_M, MAQUINA_E = LILAS_C, OURO_C, LILAS_E
CERTO = VERDE
FIO = CASCA
