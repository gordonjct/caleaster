import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import date

from src.easter_dates import (
    format_date,
    gregorian_easter,
    main,
    ordinal_suffix,
    orthodox_easter,
    parse_args,
)


REFERENCE_DATES = {
    1899: (date(1899, 4, 2), date(1899, 4, 30)),
    1900: (date(1900, 4, 15), date(1900, 4, 22)),
    1999: (date(1999, 4, 4), date(1999, 4, 11)),
    2000: (date(2000, 4, 23), date(2000, 4, 30)),
    2024: (date(2024, 3, 31), date(2024, 5, 5)),
    2025: (date(2025, 4, 20), date(2025, 4, 20)),
    2026: (date(2026, 4, 5), date(2026, 4, 12)),
    2027: (date(2027, 3, 28), date(2027, 5, 2)),
    2028: (date(2028, 4, 16), date(2028, 4, 16)),
    2029: (date(2029, 4, 1), date(2029, 4, 8)),
    2030: (date(2030, 4, 21), date(2030, 4, 28)),
    2099: (date(2099, 4, 12), date(2099, 4, 12)),
    2100: (date(2100, 3, 28), date(2100, 5, 2)),
    2199: (date(2199, 4, 14), date(2199, 4, 21)),
    2200: (date(2200, 4, 6), date(2200, 4, 6)),
}


class EasterDatesTest(unittest.TestCase):
    def test_reference_dates_match_ncal(self) -> None:
        for year, (western, orthodox) in REFERENCE_DATES.items():
            with self.subTest(year=year):
                self.assertEqual(gregorian_easter(year), western)
                self.assertEqual(orthodox_easter(year), orthodox)

    def test_format_uses_human_readable_australian_style(self) -> None:
        self.assertEqual(format_date(date(2026, 4, 5)), "5th April 2026")

    def test_ordinal_suffix_handles_teens_correctly(self) -> None:
        self.assertEqual(ordinal_suffix(1), "st")
        self.assertEqual(ordinal_suffix(2), "nd")
        self.assertEqual(ordinal_suffix(3), "rd")
        self.assertEqual(ordinal_suffix(4), "th")
        self.assertEqual(ordinal_suffix(11), "th")
        self.assertEqual(ordinal_suffix(12), "th")
        self.assertEqual(ordinal_suffix(13), "th")
        self.assertEqual(ordinal_suffix(21), "st")

    def test_parse_args_defaults_to_current_year(self) -> None:
        self.assertEqual(parse_args([]).year, date.today().year)

    def test_parse_args_rejects_out_of_range_year(self) -> None:
        with redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit):
                parse_args(["10000"])

    def test_main_prints_expected_lines(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            exit_code = main(["2026"])

        self.assertEqual(exit_code, 0)
        self.assertEqual(
            output.getvalue(),
            "Christian Easter Sunday: 5th April 2026\n"
            "Orthodox Easter Sunday:  12th April 2026\n",
        )


if __name__ == "__main__":
    unittest.main()
