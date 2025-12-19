import argparse
import sys
from bsm_option_pricer import utils
from bsm_option_pricer.BSM import BSM

SIGMA = 0.20
RISK_FREE_INTEREST_RATE = 0.06
DEFAULT_EXPIRY_DAYS = 5


def main() -> None:
    parser: argparse.ArgumentParser = argparse.ArgumentParser(
        usage=f"""
        python3 {sys.argv[0]}
        -s <spot price>
        -k <strike price>
        -v <volatility> ({SIGMA})
        -r <rate of interest> ({RISK_FREE_INTEREST_RATE})
        -t <time till expiry> ({DEFAULT_EXPIRY_DAYS})
        -o <type of option> (call | put)
        -c <step> display option chain with step
        """
    )

    parser.add_argument("-s", help="spot price of option", type=float, required=True)
    parser.add_argument("-k", help="strike price of option", type=float, required=True)
    parser.add_argument("-v", help="volatility(0.20)", type=float)
    parser.add_argument("-r", help="risk-free interest rate(0.06)", type=float)
    parser.add_argument("-t", help="time till expiry", type=float)
    parser.add_argument("-o", help="type of option: call or put", type=str)
    parser.add_argument("-c", help="display option chain with step", type=int)

    args = parser.parse_args()

    if not args.t or args.t <= 0:
        print(
            f"{utils.catppuccin['red']}Invalid expiry. Setting time till expiry to 5 days...{utils.catppuccin['reset']}\n"
        )
        args.t = DEFAULT_EXPIRY_DAYS

    if not args.v:
        args.v = SIGMA
    if not args.r:
        args.r = RISK_FREE_INTEREST_RATE
    if not args.o:
        args.o = "CALL"

    new_option: BSM = BSM(
        s=args.s, k=args.k, sigma=args.v, r=args.r, t=args.t, o=args.o
    )

    utils.print_option_value(new_option)
    utils.print_greeks(new_option.greeks)

    if args.c:
        utils.print_header()
        drawn: bool = False
        for i in range(
            int(args.k) - (args.c * 10), int(args.k) + (args.c * 10), args.c
        ):
            if i > args.s and not drawn:
                utils.print_spot_line(args.s)
                drawn = True
            line = BSM(s=args.s, k=i, sigma=args.v, r=args.r, t=args.t, o=args.o)
            utils.print_line(line)
        utils.print_footer()
