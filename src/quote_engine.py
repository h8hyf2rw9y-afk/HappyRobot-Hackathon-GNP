"""Illustrative cargo insurance quote engine used by the voice agents.

This is the same logic that runs inside the HappyRobot workflow as a
`code.run_python_sandbox` node (the `cotizar_carga` / `tool` tools).

Formula (simulated for the demo):
    rate = 0.10% + 0.05% for every risk point above 1
           (route risk + cargo risk), clamped between 0.10% and 0.50%
    cost = insured_value * rate

Risk factors are simulated. In production they would connect to the
insurer's real underwriting rates and rules.

Note: output keys stay in Spanish because the agents speak Spanish and read
these fields aloud (e.g. `tasa_prima` = premium rate, `costo_estimado` =
estimated cost).
"""

import random
import unicodedata

RISK_LEVELS = {1: "Muy bajo", 2: "Bajo", 3: "Medio", 4: "Alto", 5: "Muy alto"}  # very low ... very high

CITY_ALIASES = {
    "cdmx": "ciudad de mexico",
    "df": "ciudad de mexico",
    "mexico": "ciudad de mexico",
    "mty": "monterrey",
}

ROUTES = {
    ("monterrey", "ciudad de mexico"): 1,  # demo route, very low risk
    ("puebla", "veracruz"): 5,              # demo route, very high risk
}

CARGO_TABLE = [
    (["papel", "material"], 1),                                              # paper, materials
    (["aliment", "abarrot", "comida", "bebida"], 1),                         # food, groceries, beverages
    (["textil", "ropa"], 2),                                                 # textiles, clothing
    (["industrial", "componente", "refacc", "autoparte", "maquinaria"], 3),  # industrial parts, machinery
    (["farmac", "medic"], 4),                                                # pharmaceuticals
    (["quimic"], 4),                                                         # chemicals
    (["electron", "celular", "computad", "tecnolog"], 5),                    # electronics
]


def _norm(text):
    text = str(text or "").lower().strip()
    return "".join(
        c for c in unicodedata.normalize("NFD", text) if unicodedata.category(c) != "Mn"
    )


def route_factor(origin, destination, rng=random):
    o = CITY_ALIASES.get(_norm(origin), _norm(origin))
    d = CITY_ALIASES.get(_norm(destination), _norm(destination))
    return ROUTES.get((o, d)) or ROUTES.get((d, o)) or rng.randint(1, 5)


def cargo_factor(cargo, rng=random):
    c = _norm(cargo)
    for keywords, factor in CARGO_TABLE:
        if any(k in c for k in keywords):
            return factor
    return rng.randint(1, 5)


def premium_rate(route_risk, cargo_risk):
    rate = 0.1 + ((route_risk - 1) + (cargo_risk - 1)) * 0.05
    return max(0.1, min(0.5, rate))


def quote_cargo(origin, destination, value, currency, cargo, rng=random):
    fr = route_factor(origin, destination, rng)
    fc = cargo_factor(cargo, rng)
    value_num = float(str(value).replace(",", "").replace("$", "").strip())
    rate = premium_rate(fr, fc)
    cost = round(value_num * rate / 100, 2)
    cur = str(currency or "MXN").upper()
    return {
        "origen": str(origin),
        "destino": str(destination),
        "factor_riesgo_ruta": fr,
        "nivel_riesgo_ruta": RISK_LEVELS[fr],
        "mercancia": str(cargo),
        "factor_riesgo_mercancia": fc,
        "nivel_riesgo_mercancia": RISK_LEVELS[fc],
        "valor_asegurado": "{:,.2f} {}".format(value_num, cur),
        "moneda": cur,
        "tasa_prima": "{:.2f}%".format(rate),
        "costo_estimado": "{:,.2f} {}".format(cost, cur),
        "aviso": "Cotizacion estimada e ilustrativa; el precio final lo confirma el asesor y suscripcion.",
    }


if __name__ == "__main__":
    print(quote_cargo("Monterrey", "CDMX", 10_000_000, "MXN", "alimentos"))
    print(quote_cargo("Puebla", "Veracruz", 1_000_000, "MXN", "electronicos"))
