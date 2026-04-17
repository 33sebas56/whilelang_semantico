from pathlib import Path
from main import analyze_file


def main():
    cases_dir = Path("tests/cases")
    outputs_dir = Path("tests/outputs")
    outputs_dir.mkdir(parents=True, exist_ok=True)

    consolidated = []

    for case_file in sorted(cases_dir.glob("*.wl")):
        try:
            result = analyze_file(str(case_file))
        except Exception as e:
            result = str(e)

        output_file = outputs_dir / f"{case_file.stem}.txt"
        output_file.write_text(result + "\n", encoding="utf-8")

        consolidated.append(f"=== {case_file.name} ===")
        consolidated.append(result)
        consolidated.append("")

        print(f"{case_file.name}: listo")

    Path("tests/salidas_reales.txt").write_text("\n".join(consolidated), encoding="utf-8")
    print("\nSe generó tests/salidas_reales.txt y los archivos individuales en tests/outputs/.")


if __name__ == "__main__":
    main()
