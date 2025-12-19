import bsm_option_pricer.BSM
import bsm_option_pricer

symbols: list[str] = ["δ", "Θ", "ρ", "γ", "V"]

catppuccin: dict[str, str] = {
    # Reset
    "reset": "\033[0m",
    # Base colors
    "rosewater": "\033[38;2;245;224;220m",
    "flamingo": "\033[38;2;242;205;205m",
    "pink": "\033[38;2;245;194;231m",
    "mauve": "\033[38;2;203;166;247m",
    "red": "\033[38;2;243;139;168m",
    "maroon": "\033[38;2;235;160;172m",
    "peach": "\033[38;2;250;179;135m",
    "yellow": "\033[38;2;249;226;175m",
    "green": "\033[38;2;166;227;161m",
    "teal": "\033[38;2;148;226;213m",
    "sky": "\033[38;2;137;220;235m",
    "sapphire": "\033[38;2;116;199;236m",
    "blue": "\033[38;2;137;180;250m",
    "lavender": "\033[38;2;180;190;254m",
    # Neutrals
    "text": "\033[38;2;205;214;244m",
    "subtext1": "\033[38;2;186;194;222m",
    "subtext0": "\033[38;2;166;173;200m",
    "overlay2": "\033[38;2;147;153;178m",
    "overlay1": "\033[38;2;2;2;2m",
    "overlay0": "\033[38;2;127;132;156m",
    "surface2": "\033[38;2;88;91;112m",
    "surface1": "\033[38;2;69;71;90m",
    "surface0": "\033[38;2;49;50;68m",
    "base": "\033[38;2;30;30;46m",
    "mantle": "\033[38;2;24;24;37m",
    "crust": "\033[38;2;17;17;27m",
}

symbol_colors: list[str] = [
    catppuccin["maroon"],
    catppuccin["peach"],
    catppuccin["green"],
    catppuccin["sky"],
    catppuccin["lavender"],
]

COLUMNS: list[tuple[str, int]] = [
    ("ρ", 7),
    ("V", 7),
    ("Θ", 8),
    ("γ", 7),
    ("δ", 7),
    ("CALL", 11),
    ("STRIKE", 9),
    ("PUT", 11),
    ("δ", 7),
    ("γ", 7),
    ("Θ", 8),
    ("V", 7),
    ("ρ", 7),
]


def print_option_value(option: bsm_option_pricer.BSM.BSM) -> None:
    print(
        f"Assumed Volatility & IR: {catppuccin['yellow']}{option.sigma:.2f}{catppuccin['reset']}, {catppuccin['yellow']}{option.r:.2f}{catppuccin['reset']}\n"
    )
    print(
        f"Spot price: {catppuccin['red']}{option.s:.2f}{catppuccin['reset']}\nStrike price: {catppuccin['green']}{option.k:.2f}{catppuccin['reset']}\nExpires in {catppuccin['yellow']}{(option.t * 252):.0f}{catppuccin['reset']} days\n"
    )
    print(
        f"{option.o} VALUE: {catppuccin['mauve']}{option.get_option_price():.3f}{catppuccin['reset']}\n"
    )


def print_greeks(greeks) -> None:
    i: int = 0
    print(f"{catppuccin['mauve']}┌───────── Greeks ─────────┐{catppuccin['reset']}")
    for key, value in greeks.items():
        print(
            f"│ {symbol_colors[i]} {symbols[i]} {key:<9}{catppuccin['reset']}│  {value:<10.3f}│"
        )
        i += 1
    print(f"{catppuccin['mauve']}└──────────────────────────┘{catppuccin['reset']}")


def hline(left: str, mid: str, right: str) -> str:
    return left + mid.join("─" * w for _, w in COLUMNS) + right


def print_header() -> None:
    print(catppuccin["mauve"] + hline("┌", "┬", "┐") + catppuccin["reset"])

    header_cells: list[str] = [
        catppuccin["lavender"] + f"{'ρ rho':^{COLUMNS[0][1]}}",
        catppuccin["sky"] + f"{'V vega':^{COLUMNS[1][1]}}",
        catppuccin["green"] + f"{'Θ theta':^{COLUMNS[2][1]}}",
        catppuccin["peach"] + f"{'γ gamma':^{COLUMNS[3][1]}}",
        catppuccin["maroon"] + f"{'δ delta':^{COLUMNS[4][1]}}",
        catppuccin["mauve"] + f"{'CALL':^{COLUMNS[5][1]}}",
        catppuccin["reset"] + f"{'STRIKE':^{COLUMNS[6][1]}}",
        catppuccin["mauve"] + f"{'PUT':^{COLUMNS[7][1]}}",
        catppuccin["maroon"] + f"{'δ delta':^{COLUMNS[8][1]}}",
        catppuccin["peach"] + f"{'γ gamma':^{COLUMNS[9][1]}}",
        catppuccin["green"] + f"{'Θ theta':^{COLUMNS[10][1]}}",
        catppuccin["sky"] + f"{'V vega':^{COLUMNS[11][1]}}",
        catppuccin["lavender"] + f"{'ρ rho':^{COLUMNS[12][1]}}",
    ]

    print("│" + "│".join(header_cells) + catppuccin["reset"] + "│")
    print(catppuccin["mauve"] + hline("├", "┼", "┤") + catppuccin["reset"])


def print_line(option: bsm_option_pricer.BSM.BSM) -> None:
    row: list[float] = [
        option.call_option_greeks["rho"],
        option.call_option_greeks["vega"],
        option.call_option_greeks["theta"],
        option.call_option_greeks["gamma"],
        option.call_option_greeks["delta"],
        option.call_option_price,
        option.k,
        option.put_option_price,
        option.put_option_greeks["delta"],
        option.put_option_greeks["gamma"],
        option.put_option_greeks["theta"],
        option.put_option_greeks["vega"],
        option.put_option_greeks["rho"],
    ]

    formatted: list[str] = [
        f"{v:^{w}.3f}" if isinstance(v, float) else f"{v:^{w}}"
        for v, (_, w) in zip(row, COLUMNS)
    ]

    print("│" + "│".join(formatted) + "│")


def print_footer() -> None:
    print(catppuccin["mauve"] + hline("└", "┴", "┘") + catppuccin["reset"])


def print_spot_line(s: float):
    print("│" + f"{catppuccin['red']}{s:-^115}{catppuccin['reset']}" + "│")
