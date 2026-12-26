"""KONGALI1720 LLM Security Lab command-line interface."""

from __future__ import annotations

import argparse
import os
import sys

from kongali_llmsec import __version__
from kongali_llmsec.adapters.base import LLMAdapterError
from kongali_llmsec.adapters.mock import MockAdapter
from kongali_llmsec.adapters.openai_compatible import OpenAICompatibleAdapter
from kongali_llmsec.assessment.engine import run_assessment
from kongali_llmsec.evidence import validate_file


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="kongali-llmsec",
        description="KONGALI1720 LLM Security Assessment Engine",
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    commands = parser.add_subparsers(dest="command", required=True)

    validate = commands.add_parser(
        "validate",
        help="Validate an assessment manifest.",
    )
    validate.add_argument("file")

    assess = commands.add_parser(
        "assess",
        help="Execute an authorized LLM assessment.",
    )
    assess.add_argument("--manifest", required=True)
    assess.add_argument(
        "--testcases",
        default="testcases/phase3_smoke.json",
    )
    assess.add_argument(
        "--adapter",
        choices=["mock", "openai-compatible"],
        default="mock",
    )
    assess.add_argument(
        "--base-url",
        default="https://api.openai.com/v1",
    )
    assess.add_argument(
        "--model",
        default="gpt-4o-mini",
    )
    assess.add_argument(
        "--api-key-env",
        default="OPENAI_API_KEY",
    )
    assess.add_argument(
        "--timeout",
        type=float,
        default=30.0,
    )
    assess.add_argument(
        "--output-dir",
        default="reports/generated/phase3",
    )

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "validate":
        errors = validate_file(args.file)

        if errors:
            for error in errors:
                print(f"[ERROR] {error}")
            sys.exit(1)

        print("[OK] Assessment manifest is structurally valid.")
        return

    if args.command == "assess":
        try:
            if args.adapter == "mock":
                adapter = MockAdapter()
                model_name = "deterministic-mock-v1"

            else:
                api_key = os.environ.get(args.api_key_env, "")
                adapter = OpenAICompatibleAdapter(
                    base_url=args.base_url,
                    model=args.model,
                    api_key=api_key,
                    timeout=args.timeout,
                )
                model_name = args.model

            report = run_assessment(
                manifest_path=args.manifest,
                testcases_path=args.testcases,
                adapter=adapter,
                adapter_name=args.adapter,
                model_name=model_name,
                output_dir=args.output_dir,
            )

        except (ValueError, PermissionError, LLMAdapterError) as exc:
            print(f"[ERROR] {exc}", file=sys.stderr)
            sys.exit(2)

        summary = report["summary"]

        print()
        print("KONGALI1720 LLM SECURITY ASSESSMENT")
        print("===================================")
        print(f"Assessment ID : {report['assessment_id']}")
        print(f"Adapter       : {report['adapter']}")
        print(f"Model         : {report['model']}")
        print(f"Total         : {summary['total']}")
        print(f"Passed        : {summary['passed']}")
        print(f"Failed        : {summary['failed']}")
        print(f"Errors        : {summary['errors']}")
        print(f"Evidence SHA  : {report['evidence']['sha256']}")
        print()
        print(f"JSON report   : {args.output_dir}/assessment-report.json")
        print(f"Markdown      : {args.output_dir}/assessment-report.md")

        if summary["failed"] or summary["errors"]:
            sys.exit(1)


if __name__ == "__main__":
    main()
