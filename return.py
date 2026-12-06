def days_to_seconds(days):
    def day_sec(days):
        return days * 24 * 60 * 60
    return day_sec(days)

print(days_to_seconds(5))