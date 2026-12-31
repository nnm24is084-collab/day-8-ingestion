from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine

analyzer = AnalyzerEngine()
anonymizer = AnonymizerEngine()


def mask_pii(text: str) -> str:
    results = analyzer.analyze(
        text=text,
        language="en"
    )

    anonymized = anonymizer.anonymize(
        text=text,
        analyzer_results=results
    )

    return anonymized.text


if __name__ == "__main__":
    sample = (
        "My name is John Smith and my email is "
        "john@example.com"
    )

    print("Original:", sample)
    print("Masked:", mask_pii(sample))