"""
Sistema de Monitoramento de Reservatório de Água
"""

from colorama import Fore, Style, init

# Inicializa o colorama (autoreset=False para controle manual)
init(autoreset=False)

# Lista com os dados de cada nível: (situação, cor)
niveis_reservatorio = [
    ("Nível 1 - Muito baixo (crítico)", Fore.RED),
    ("Nível 2 - Baixo",                 Fore.YELLOW),
    ("Nível 3 - Médio",                 Fore.GREEN),
    ("Nível 4 - Alto",                  Fore.CYAN),
    ("Nível 5 - Muito alto (alerta)",   Fore.BLUE),
]


def obter_cor_nivel(nivel: int) -> tuple:
    """
    Retorna a mensagem e a cor correspondente ao nível informado.

    Parâmetros:
        nivel (int): Número do nível entre 1 e 5.

    Retorna:
        tuple: (mensagem, cor) do nível solicitado.

    Lança:
        ValueError: Se o nível estiver fora do intervalo válido.
    """
    if nivel < 1 or nivel > len(niveis_reservatorio):
        raise ValueError(f"Nível inválido: {nivel}. Informe um valor entre 1 e 5.")
    
    mensagem, cor = niveis_reservatorio[nivel - 1]
    return mensagem, cor


def exibir_status(nivel: int) -> None:
    """
    Exibe no terminal a situação do reservatório com a cor correspondente.

    Parâmetros:
        nivel (int): Número do nível entre 1 e 5.
    """
    try:
        mensagem, cor = obter_cor_nivel(nivel)
        print(cor + f"  >>> {mensagem} <<<" + Style.RESET_ALL)
    except ValueError as erro:
        print(Fore.RED + f"[ERRO] {erro}" + Style.RESET_ALL)


def exibir_todos_os_niveis() -> None:
    """Exibe todos os níveis do reservatório com suas respectivas cores."""
    print("\n" + "=" * 45)
    print("  SISTEMA DE MONITORAMENTO DE RESERVATÓRIO")
    print("=" * 45)
    for i in range(1, len(niveis_reservatorio) + 1):
        exibir_status(i)
    print("=" * 45 + "\n")


# ── Simulação ──────────────────────────────────────
if __name__ == "__main__":
    # Exibe todos os níveis como demonstração
    exibir_todos_os_niveis()

    # Simula a leitura de um nível específico do sensor
    nivel_atual = 2          # <- altere este valor para testar (1 a 5)

    print("Leitura atual do sensor:")
    exibir_status(nivel_atual)

    # Restaura o estilo padrão do terminal
    print(Style.RESET_ALL)

    input("\nPressione ENTER para sair...")
