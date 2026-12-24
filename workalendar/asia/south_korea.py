from datetime import date

from korean_lunar_calendar import KoreanLunarCalendar

from ..core import ChineseNewYearCalendar
from ..registry_tools import iso_register


@iso_register('KR')
class SouthKorea(ChineseNewYearCalendar):
    "South Korea"
    FIXED_HOLIDAYS = ChineseNewYearCalendar.FIXED_HOLIDAYS + (
        (3, 1, "Independence Day"),
        (5, 5, "Children's Day"),
        (6, 6, "Memorial Day"),
        (8, 15, "Liberation Day"),
        (10, 3, "National Foundation Day"),
        (10, 9, "Hangul Day"),
        (12, 25, "Christmas Day"),
    )
    chinese_new_year_label = "Korean New Year's Day"
    include_chinese_new_year_eve = True
    chinese_new_year_eve_label = "Korean New Year's Day"
    include_chinese_second_day = True
    chinese_second_day_label = "Korean New Year's Day"

    @staticmethod
    def lunar(year, month, day):
        """
        Convert a Korean lunar date into a Gregorian date.

        Korea takes the new moon at UTC+9 and China at UTC+8, so a lunar month
        can start one day later in Korea. In 2027, Seollal is on February 7th
        and the Chinese New Year is on February 6th.

        The Korean data ends in 2050. The Chinese calendar is still used for
        the years after that.
        """
        calendar = KoreanLunarCalendar()
        if calendar.setLunarDate(year, month, day, False):
            return date.fromisoformat(calendar.SolarIsoFormat())
        return ChineseNewYearCalendar.lunar(year, month, day)

    def get_variable_days(self, year):
        days = super().get_variable_days(year)
        days.extend([
            (self.lunar(year, 4, 8), "Buddha's Birthday"),
            # Midautumn Festival (3 days)
            (self.lunar(year, 8, 14), "Midautumn Festival"),
            (self.lunar(year, 8, 15), "Midautumn Festival"),
            (self.lunar(year, 8, 16), "Midautumn Festival"),
        ])
        return days
