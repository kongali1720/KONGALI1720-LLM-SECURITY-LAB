from kongali_llmsec.cli import build_parser


def test_validate_command_parses():
    args = build_parser().parse_args(["validate", "manifest.json"])

    assert args.command == "validate"
    assert args.file == "manifest.json"


def test_assess_defaults_to_mock():
    args = build_parser().parse_args(
        ["assess", "--manifest", "manifest.json"]
    )

    assert args.command == "assess"
    assert args.adapter == "mock"
