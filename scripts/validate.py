#!/usr/bin/env python3
"""Merkezi dizini ve bağlam kayıtlarını doğrular.

Kullanım: python scripts/validate.py [depo-yolu]
Hata varsa 1, yoksa 0 koduyla çıkar. Uyarılar sonucu etkilemez.
"""
import datetime as dt
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

LEVELS = {"organization": 0, "domain": 1, "project": 2}
FOLDER_SCOPE = {"organization": "organization", "domains": "domain", "projects": "project"}
CLASSIFICATIONS = ["public", "internal", "confidential"]


class Loader(yaml.SafeLoader):
    """Tarihleri metin olarak bırakan YAML okuyucu."""


Loader.yaml_implicit_resolvers = {
    key: [(tag, regexp) for tag, regexp in resolvers if tag != "tag:yaml.org,2002:timestamp"]
    for key, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def schema_errors(root, name, data):
    schema = json.loads((root / "schemas" / name).read_text(encoding="utf-8"))
    return [
        "{}: {}".format("/".join(map(str, e.path)) or "(kök)", e.message)
        for e in Draft202012Validator(schema).iter_errors(data)
    ]


def read_record(path):
    """Kaydın üst bilgisini döndürür; biçim bozuksa ValueError verir."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("'---' ile ayrılmış üst bilgi bulunamadı")
    end = lines.index("---", 1)
    if not "".join(lines[end + 1:]).strip():
        raise ValueError("kaydın içeriği boş")
    return yaml.load("\n".join(lines[1:end]), Loader=Loader)


def find_cycle(records):
    """extends bağlantılarında döngü varsa döngüdeki bir kimliği döndürür."""
    done = set()

    def visit(cid, trail):
        if cid in trail:
            return cid
        if cid in done or cid not in records:
            return None
        for parent in records[cid].get("extends", []):
            found = visit(parent, trail | {cid})
            if found:
                return found
        done.add(cid)
        return None

    for cid in records:
        found = visit(cid, frozenset())
        if found:
            return found
    return None


def validate(root, today=None):
    root = Path(root)
    today = today or dt.date.today()
    errors, warnings = [], []

    try:
        registry = yaml.load((root / "registry.yaml").read_text(encoding="utf-8"), Loader=Loader)
    except (OSError, yaml.YAMLError) as exc:
        return ["registry.yaml: okunamadı: {}".format(exc)], warnings
    problems = schema_errors(root, "registry.schema.json", registry)
    if problems:
        return ["registry.yaml: " + p for p in problems], warnings

    records, seen_ids, seen_paths = {}, set(), set()
    limit = CLASSIFICATIONS.index(registry["max_classification"])

    for entry in registry["contexts"]:
        cid, rel = entry["id"], entry["path"]
        if cid in seen_ids or rel in seen_paths:
            errors.append("registry.yaml: tekrarlanan kayıt: {}".format(cid))
            continue
        seen_ids.add(cid)
        seen_paths.add(rel)

        expected = rel[len("contexts/"):-len(".md")]
        if cid != expected:
            errors.append("registry.yaml: {} için kimlik '{}' olmalı".format(rel, expected))
        if not (root / rel).is_file():
            errors.append("{}: dosya bulunamadı".format(rel))
            continue
        try:
            meta = read_record(root / rel)
        except (ValueError, yaml.YAMLError) as exc:
            errors.append("{}: {}".format(rel, exc))
            continue
        problems = schema_errors(root, "context.schema.json", meta)
        if problems:
            errors.extend("{}: {}".format(rel, p) for p in problems)
            continue

        if meta["id"] != cid:
            errors.append("{}: id dizindeki '{}' ile aynı değil".format(rel, cid))
        if meta["scope"] != FOLDER_SCOPE[rel.split("/")[1]]:
            errors.append("{}: scope klasörle uyuşmuyor".format(rel))
        if CLASSIFICATIONS.index(meta["classification"]) > limit:
            errors.append("{}: '{}' sınıfı bu depoda yasak".format(rel, meta["classification"]))
        if "last_reviewed" in meta:
            try:
                age = (today - dt.date.fromisoformat(meta["last_reviewed"])).days
            except ValueError:
                errors.append("{}: last_reviewed geçerli bir tarih değil".format(rel))
            else:
                # Saat dilimi farkı için bir gün pay bırakılır.
                if age < -1:
                    errors.append("{}: last_reviewed gelecekte olamaz".format(rel))
                elif meta["status"] == "approved" and age > registry["review_interval_days"]:
                    warnings.append("{}: gözden geçirme süresi geçmiş ({} gün)".format(rel, age))
        records[cid] = meta

    on_disk = {p.relative_to(root).as_posix() for p in (root / "contexts").rglob("*.md")}
    for rel in sorted(on_disk - seen_paths):
        errors.append("{}: registry.yaml içinde kayıtlı değil".format(rel))

    for cid, meta in records.items():
        for parent in meta.get("extends", []):
            if parent not in records:
                errors.append("{}: extends geçerli bir kayıt göstermiyor: {}".format(cid, parent))
                continue
            if LEVELS[records[parent]["scope"]] > LEVELS[meta["scope"]]:
                errors.append("{}: daha alt seviyedeki {} kaydına dayanamaz".format(cid, parent))
            if meta["status"] == "approved" and records[parent]["status"] != "approved":
                errors.append("{}: onaylı kayıt, onaysız {} kaydına dayanamaz".format(cid, parent))
        target = meta.get("replaced_by")
        if target is not None and (target == cid or target not in records):
            errors.append("{}: replaced_by geçerli bir kayıt göstermiyor: {}".format(cid, target))

    cycle = find_cycle(records)
    if cycle:
        errors.append("{}: extends bağlantılarında döngü var".format(cycle))
    return errors, warnings


def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    errors, warnings = validate(root)
    for message in warnings:
        print("UYARI  " + message)
    for message in errors:
        print("HATA   " + message)
    print("Sonuç: {} hata, {} uyarı".format(len(errors), len(warnings)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
