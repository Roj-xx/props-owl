"""Write data/schema/*.schema.json from the models: python -m propsowl.export_schema"""

import json

from propsowl import config, schema

FILES = {
    "meta": schema.Meta,
    "picks": schema.PicksFile,
    "props": schema.PropsFile,
    "record": schema.RecordFile,
    "pending": schema.PendingFile,
    "history": schema.HistoryLine,
    "elo": schema.EloFile,
}


def build() -> dict[str, dict]:
    return {
        f"{name}.schema.json": model.model_json_schema(mode="serialization")
        for name, model in FILES.items()
    }


def main() -> None:
    config.SCHEMA_DIR.mkdir(parents=True, exist_ok=True)
    for name, body in build().items():
        text = json.dumps(body, indent=2) + "\n"
        (config.SCHEMA_DIR / name).write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
