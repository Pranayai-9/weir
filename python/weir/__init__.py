import sys
import argparse
from weir.diagnostics import explain_error
from weir.compiler import compile_file

def main():
    parser = argparse.ArgumentParser(prog="python -m weir")
    subparsers = parser.add_subparsers(dest="command")

    explain_parser = subparsers.add_parser("explain")
    explain_parser.add_argument("code")

    check_parser = subparsers.add_parser("check")
    check_parser.add_argument("file")

    args = parser.parse_args()

    if args.command == "explain":
        print(explain_error(args.code))
    elif args.command == "check":
        try:
            compile_file(args.file)
        except Exception as e:
            print(f"Error checking {args.file}: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()