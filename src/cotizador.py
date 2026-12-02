"""Cotizador ilustrativo de seguro de carga usado por los agentes de voz.

Es la misma logica que corre dentro del workflow de HappyRobot como nodo
`code.run_python_sandbox` (herramientas `cotizar_carga` y `tool`).

Formula (simulada para la demo):
    tasa = 0.10% + 0.05% por cada punto de riesgo arriba de 1
           (riesgo de ruta + riesgo de mercancia), acotada entre 0.10% y 0.50%
    costo = valor_asegurado * tasa

Los factores de riesgo son simulados. En produccion se conectarian a las
tarifas y reglas reales de suscripcion de la aseguradora.
"""

import random
import unicodedata

NIVELES = {1: "Muy bajo", 2: "Bajo", 3: "Medio", 4: "Alto", 5: "Muy alto"}

ALIAS_CIUDADES = {
    "cdmx": "ciudad de mexico",
    "df": "ciudad de mexico",
    "mexico": "ciudad de mexico",
    "mty": "monterrey",
}

RUTAS = {
    ("monterrey", "ciudad de mexico"): 1,  # ruta de demo de riesgo muy bajo
    ("puebla", "veracruz"): 5,              # ruta de demo de riesgo muy alto
}

TABLA_MERCANCIA = [
    (["papel", "material"], 1),
    (["aliment", "abarrot", "comida", "bebida"], 1),
    (["textil", "ropa"], 2),
    (["industrial", "componente", "refacc", "autoparte", "maquinaria"], 3),
    (["farmac", "medic"], 4),
    (["quimic"], 4),
    (["electron", "celular", "computad", "tecnolog"], 5),
]


def _norm(texto):
    texto = str(texto or "").lower().strip()
    return "".join(
        c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn"
    )


def factor_ruta(origen, destino, rng=random):
    o = ALIAS_CIUDADES.get(_norm(origen), _norm(origen))
    d = ALIAS_CIUDADES.get(_norm(destino), _norm(destino))
    return RUTAS.get((o, d)) or RUTAS.get((d, o)) or rng.randint(1, 5)


def factor_mercancia(mercancia, rng=random):
    m = _norm(mercancia)
    for claves, factor in TABLA_MERCANCIA:
        if any(clave in m for clave in claves):
            return factor
    return rng.randint(1, 5)


def tasa_prima(fr, fm):
    tasa = 0.1 + ((fr - 1) + (fm - 1)) * 0.05
    return max(0.1, min(0.5, tasa))


def cotizar_carga(origen, destino, valor, moneda, mercancia, rng=random):
    fr = factor_ruta(origen, destino, rng)
    fm = factor_mercancia(mercancia, rng)
    valor_num = float(str(valor).replace(",", "").replace("$", "").strip())
    tasa = tasa_prima(fr, fm)
    costo = round(valor_num * tasa / 100, 2)
    moneda_txt = str(moneda or "MXN").upper()
    return {
        "origen": str(origen),
        "destino": str(destino),
        "factor_riesgo_ruta": fr,
        "nivel_riesgo_ruta": NIVELES[fr],
        "mercancia": str(mercancia),
        "factor_riesgo_mercancia": fm,
        "nivel_riesgo_mercancia": NIVELES[fm],
        "valor_asegurado": "{:,.2f} {}".format(valor_num, moneda_txt),
        "moneda": moneda_txt,
        "tasa_prima": "{:.2f}%".format(tasa),
        "costo_estimado": "{:,.2f} {}".format(costo, moneda_txt),
        "aviso": "Cotizacion estimada e ilustrativa; el precio final lo confirma el asesor y suscripcion.",
    }


if __name__ == "__main__":
    print(cotizar_carga("Monterrey", "CDMX", 10_000_000, "MXN", "alimentos"))
    print(cotizar_carga("Puebla", "Veracruz", 1_000_000, "MXN", "electronicos"))
