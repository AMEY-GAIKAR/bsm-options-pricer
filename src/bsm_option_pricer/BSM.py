# https://en.wikipedia.org/wiki/Black%E2%80%93Scholes_model

import numpy as np
from scipy.stats import norm


class BSM:
    def __init__(
        self, s: float, k: float, sigma: float, r: float, t: float, o: str
    ) -> None:
        self.s: float = s
        self.k: float = k
        self.sigma: float = sigma
        self.r: float = r
        self.t: float = t / 252
        self.o: str = o

        self.d_plus: float = self.calculate_d_plus()
        self.d_minus: float = self.calculate_d_minus()

        self.greeks = self.calculate_greeks()
        self.call_option_greeks = self.calculate_call_option_greeks()
        self.put_option_greeks = self.calculate_put_option_greeks()

        self.option_price: float = self.set_option_price()
        self.call_option_price: float = self.calculate_call_option_price()
        self.put_option_price: float = self.calculate_put_option_price()

    def calculate_d_plus(self) -> float:
        return (np.log(self.s / self.k) + (self.r + (self.sigma**2 / 2)) * self.t) / (
            self.sigma * np.sqrt(self.t)
        )

    def calculate_d_minus(self) -> float:
        return self.d_plus - (self.sigma * np.sqrt(self.t))

    def calculate_call_option_price(self) -> float:
        call_price: float = norm.cdf(self.d_plus) * self.s - (
            norm.cdf(self.d_minus) * self.k * np.exp(-self.r * self.t)
        )

        return call_price

    def calculate_put_option_price(self) -> float:
        put_price: float = (
            norm.cdf(-self.d_minus) * self.k * np.exp(-self.r * self.t)
            - norm.cdf(-self.d_plus) * self.s
        )

        return put_price

    def set_option_price(self) -> float:
        if self.o == "CALL":
            return self.calculate_call_option_price()
        else:
            return self.calculate_put_option_price()

    def get_option_price(self) -> float:
        return self.option_price

    def get_call_option_price(self) -> float:
        return self.call_option_price

    def get_put_option_price(self) -> float:
        return self.put_option_price

    def calculate_greeks(self) -> dict[str, float]:
        greeks = {}

        if self.o.upper() == "CALL":
            greeks["delta"] = norm.cdf(self.d_plus)
            greeks["theta"] = (
                (-self.s * self.sigma * norm.pdf(self.d_plus)) / (2 * np.sqrt(self.t))
                - self.r * self.k * np.exp(-self.r * self.t) * norm.cdf(self.d_minus)
            ) / 252
            greeks["rho"] = (
                self.k * self.t * np.exp(-self.r * self.t) * norm.cdf(self.d_minus)
            ) / 100
        elif self.o.upper() == "PUT":
            greeks["delta"] = norm.cdf(self.d_plus) - 1
            greeks["theta"] = (
                (-self.s * self.sigma * norm.pdf(self.d_plus)) / (2 * np.sqrt(self.t))
                + self.r * self.k * np.exp(-self.r * self.t) * norm.cdf(-self.d_minus)
            ) / 252
            greeks["rho"] = (
                -self.k * self.t * np.exp(-self.r * self.t) * norm.cdf(-self.d_minus)
            ) / 100

        greeks["gamma"] = norm.pdf(self.d_plus) / (
            self.s * self.sigma * np.sqrt(self.t)
        )

        greeks["vega"] = self.s * norm.pdf(self.d_plus) * np.sqrt(self.t) / 100

        return greeks

    def calculate_call_option_greeks(self):
        greeks = {}

        greeks["delta"] = norm.cdf(self.d_plus)
        greeks["theta"] = (
            (-self.s * self.sigma * norm.pdf(self.d_plus)) / (2 * np.sqrt(self.t))
            - self.r * self.k * np.exp(-self.r * self.t) * norm.cdf(self.d_minus)
        ) / 252
        greeks["rho"] = (
            self.k * self.t * np.exp(-self.r * self.t) * norm.cdf(self.d_minus)
        ) / 100

        greeks["gamma"] = norm.pdf(self.d_plus) / (
            self.s * self.sigma * np.sqrt(self.t)
        )

        greeks["vega"] = self.s * norm.pdf(self.d_plus) * np.sqrt(self.t) / 100

        return greeks

    def calculate_put_option_greeks(self) -> dict[str, float]:
        greeks = {}

        greeks["delta"] = norm.cdf(self.d_plus) - 1
        greeks["theta"] = (
            (-self.s * self.sigma * norm.pdf(self.d_plus)) / (2 * np.sqrt(self.t))
            + self.r * self.k * np.exp(-self.r * self.t) * norm.cdf(-self.d_minus)
        ) / 252
        greeks["rho"] = (
            -self.k * self.t * np.exp(-self.r * self.t) * norm.cdf(-self.d_minus)
        ) / 100

        greeks["gamma"] = norm.pdf(self.d_plus) / (
            self.s * self.sigma * np.sqrt(self.t)
        )

        greeks["vega"] = self.s * norm.pdf(self.d_plus) * np.sqrt(self.t) / 100

        return greeks
