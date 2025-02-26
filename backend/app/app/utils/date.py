import datetime


def jst_to_utc(dateString: str, dateFormat: str) -> datetime.datetime:
    return (
        datetime.datetime.strptime(dateString, dateFormat)
        .replace(tzinfo=datetime.timezone(datetime.timedelta(hours=9)))
        .astimezone(datetime.timezone.utc)
        .replace(tzinfo=None)
    )
