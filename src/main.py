"""Run the educational Breast Cancer Diagnostic demonstration."""

from diagnostic_demo import classify_demo_features, get_demo_explanation


def main():
    print("=" * 62)
    print("       BREAST CANCER FEATURE CLASSIFICATION DEMO")
    print("=" * 62)
    print("\nIMPORTANT: Educational demonstration only.")
    print("It is not a medical diagnosis or a validated screening tool.")

    # These are fictional values created only to demonstrate the program.
    sample_cases = [
        {
            "name": "Fictional example A",
            "mean_radius": 14.0,
            "mean_texture": 20.0,
            "mean_perimeter": 90.0,
        },
        {
            "name": "Fictional example B",
            "mean_radius": 18.5,
            "mean_texture": 27.0,
            "mean_perimeter": 118.0,
        },
    ]

    for case in sample_cases:
        category = classify_demo_features(
            case["mean_radius"],
            case["mean_texture"],
            case["mean_perimeter"],
        )

        print(f"\n{case['name']}")
        print(f"  Mean radius:    {case['mean_radius']}")
        print(f"  Mean texture:   {case['mean_texture']}")
        print(f"  Mean perimeter:{case['mean_perimeter']}")
        print(f"  Demo category:  {category}")
        print(f"  Explanation:    {get_demo_explanation(category)}")

    print("\nDemo completed. Do not use these results for health decisions.")


if __name__ == "__main__":
    main()
