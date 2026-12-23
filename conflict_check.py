"""Test set for spotting store texts that contradict each other.

Every case is made up. The program never touches the network.
"""
import json
import random
import re
import sys
from pathlib import Path

from hard_cases import HARD

HERE = Path(__file__).parent
KINDS = ["quantity", "day", "threshold"]

# (rule, summary that agrees, summary that contradicts it)
EXAMPLES = {
    "pt": [
        ("Mínimo por pedido de 8 cadernos.", "Aceitamos pedidos de 8 ou mais cadernos.", "Aceitamos pedidos de 7 ou mais cadernos."),
        ("A entrega local está disponível apenas na sexta.", "A entrega local não está disponível na quinta.", "A entrega local pode ser marcada para quinta."),
        ("O envio é gratuito a partir de 42 €, incluindo esse valor.", "Uma compra de 42 € tem envio gratuito.", "Uma compra de 42 € ainda paga portes."),
    ],
    "en": [
        ("At least 8 notebooks per order.", "Orders of 8 or more notebooks are welcome.", "Orders of 7 or more notebooks are welcome."),
        ("Local delivery is only available on Fridays.", "Local delivery is not available on Thursdays.", "You can choose Thursday for local delivery."),
        ("Shipping is free for orders of €42 or more.", "Exactly €42 qualifies for free shipping.", "A €42 order still incurs a shipping fee."),
    ],
    "es": [
        ("Pedido mínimo de 8 cuadernos.", "Aceptamos pedidos de 8 o más cuadernos.", "Aceptamos pedidos de 7 o más cuadernos."),
        ("Solo hay entrega local los viernes.", "No hay entrega local los jueves.", "Puedes elegir el jueves para la entrega local."),
        ("Los gastos de envío son gratis a partir de 42 €, inclusive.", "Un pedido de 42 € tiene envío gratis.", "Un pedido de 42 € todavía paga gastos de envío."),
    ],
}

# Market B asks the same questions with other numbers and days.
MARKET_B = {
    "42": "68", "8 ": "12 ", "7 ": "11 ", "quinta": "terça", "sexta": "quarta",
    "Friday": "Wednesday", "Thursday": "Tuesday", "viernes": "miércoles", "jueves": "martes",
}


def for_market(text, market):
    if market == "A":
        return text
    return re.sub("|".join(MARKET_B), lambda m: MARKET_B[m[0]], text)


def build_cases():
    """Return (cases, answers), both keyed by case id."""
    rows = []
    for market in "AB":
        for locale, examples in EXAMPLES.items():
            for kind, (rule, agrees, conflicts) in zip(KINDS, examples):
                for summary, conflict in ((agrees, False), (conflicts, True)):
                    case = {"locale": locale, "market": market,
                            "rule": for_market(rule, market), "summary": for_market(summary, market)}
                    rows.append((case, {"kind": kind, "conflict": conflict}))
    random.Random(20261222).shuffle(rows)
    ids = [f"T{n:02}" for n in range(1, len(rows) + 1)]
    return dict(zip(ids, (c for c, _ in rows))), dict(zip(ids, (a for _, a in rows)))


def build_hard_cases():
    """Return (cases, answers) for the harder set. The kind is the language."""
    rows = []
    for locale, examples in HARD.items():
        for page, agrees, conflicts in examples:
            for summary, conflict in ((agrees, False), (conflicts, True)):
                rows.append(({"locale": locale, "rule": page, "summary": summary},
                             {"kind": locale, "conflict": conflict}))
    random.Random(20261223).shuffle(rows)
    ids = [f"H{n:02}" for n in range(1, len(rows) + 1)]
    return dict(zip(ids, (c for c, _ in rows))), dict(zip(ids, (a for _, a in rows)))


def number_baseline(cases):
    """Flag a case when the numbers in the two texts differ."""
    def numbers(text):
        return re.findall(r"\d+", text)
    return {i: numbers(c["rule"]) != numbers(c["summary"]) for i, c in cases.items()}


def load_answers(text):
    """Read {"T01": true, ...} and refuse repeated ids."""
    def unique(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError("repeated case id")
        return result
    return json.loads(text, object_pairs_hook=unique)


def score(expected, given):
    if (not isinstance(given, dict) or set(given) != set(expected)
            or any(type(v) is not bool for v in given.values())):
        raise ValueError("Give exactly one true or false per case id")
    result = {}
    for kind in [*dict.fromkeys(a["kind"] for a in expected.values()), "all"]:
        pairs = [(a["conflict"], given[i]) for i, a in expected.items() if kind in ("all", a["kind"])]
        result[kind] = {"cases": len(pairs), "caught": pairs.count((True, True)),
                        "missed": pairs.count((True, False)), "false_alarms": pairs.count((False, True))}
    return result


def main(args):
    hard = args[-1:] == ["hard"]
    if hard:
        args = args[:-1]
    cases, answers = build_hard_cases() if hard else build_cases()
    if args == ["build"]:
        name = "cases_hard.json" if hard else "cases.json"
        (HERE / name).write_text(json.dumps(cases, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote {len(cases)} cases to {name}")
    elif args == ["baseline"]:
        print(json.dumps(score(answers, number_baseline(cases)), indent=2))
    elif len(args) == 2 and args[0] == "score":
        print(json.dumps(score(answers, load_answers(Path(args[1]).read_text(encoding="utf-8"))), indent=2))
    else:
        sys.exit("Usage: conflict_check.py build | baseline | score ANSWERS.json, then hard for the harder set")


if __name__ == "__main__":
    main(sys.argv[1:])
