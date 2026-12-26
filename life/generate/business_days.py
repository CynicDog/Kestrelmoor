"""Ireland's bank holidays and the TARGET2 calendar, 2005 to 2026 (the rules, not a list)."""

from datetime import date, timedelta


def easter(y):
    """Easter Sunday, the anonymous Gregorian algorithm."""
    a, b, c = y % 19, y // 100, y % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31
    return date(y, month, (h + l - 7 * m + 114) % 31 + 1)


def first_monday(y, m):
    d = date(y, m, 1)
    return d + timedelta(days=(7 - d.weekday()) % 7)


def last_monday(y, m):
    d = date(y + (m == 12), m % 12 + 1, 1) - timedelta(days=1)
    return d - timedelta(days=d.weekday())


def bank_holidays(y):
    """Ireland's public holidays of a year, and a day off for one that falls at a weekend (as banks close)."""
    days = {date(y, 1, 1): "New Year's Day", date(y, 3, 17): "St Patrick's Day",
            easter(y) + timedelta(days=1): "Easter Monday", first_monday(y, 5): "May bank holiday",
            first_monday(y, 6): "June bank holiday", first_monday(y, 8): "August bank holiday",
            last_monday(y, 10): "October bank holiday", date(y, 12, 25): "Christmas Day",
            date(y, 12, 26): "St Stephen's Day"}
    if y >= 2023:  # St Brigid's Day: the first Monday of February, or 1 February where that is a Friday
        feb1 = date(y, 2, 1)
        days[feb1 if feb1.weekday() == 4 else first_monday(y, 2)] = "St Brigid's Day"
    out = dict(days)
    for d, name in sorted(days.items()):
        if d.weekday() >= 5:
            sub = d + timedelta(days=1)
            while sub.weekday() >= 5 or sub in out:
                sub += timedelta(days=1)
            out[sub] = name + " (day off)"
    return out


def target_closed(d):
    """Whether TARGET2 is closed: a weekend, New Year's Day, Good Friday, Easter Monday, 1 May, 25 and 26 December."""
    e = easter(d.year)
    return d.weekday() >= 5 or d in (date(d.year, 1, 1), e - timedelta(days=2), e + timedelta(days=1),
                                     date(d.year, 5, 1), date(d.year, 12, 25), date(d.year, 12, 26))


class Calendar:
    def __init__(self, first, last):
        self.holidays = {}
        for y in range(first.year, last.year + 1):
            self.holidays.update(bank_holidays(y))
        self.days = []
        d = first
        while d <= last:
            self.days.append(d)
            d += timedelta(days=1)
        self.business = [d for d in self.days if d.weekday() < 5 and d not in self.holidays]
        self.business_set = set(self.business)
        self.target = [d for d in self.days if not target_closed(d)]
        self.target_set = set(self.target)

    def is_business(self, d):
        return d in self.business_set

    def add_business(self, d, n):
        """The n-th Irish business day after `d`."""
        while n > 0:
            d += timedelta(days=1)
            if d in self.business_set:
                n -= 1
        return d

    def settle_on(self, d):
        """The first TARGET2 day that is also an Irish business day, on or after `d`: when a debit due then settles."""
        while d not in self.target_set or d not in self.business_set:
            d += timedelta(days=1)
        return d
