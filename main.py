
from utilities import load_design, save_report
from algorithm import analyze_design


def main():
    input_file = "data/sample_input.txt"
    output_file = "data/sample_output.txt"

    try:
        design = load_design(input_file)

        violations = analyze_design(design)

        save_report(output_file, violations)

        print("\nPCB DESIGN RULE ANALYZER")
        print("=" * 35)

        if violations:
            print("Design rule violations detected:\n")

            for violation in violations:
                print("- " + violation)
        else:
            print("No design rule violations found.")

        print(
            f"\nTotal violations: {len(violations)}"
        )

        print(f"Report saved to: {output_file}")

    except (ValueError, OSError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
