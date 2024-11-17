import { DateTime } from 'luxon';

export const fromISO = (datetime: string) => {
  // If no zone set, default zone is system's local zone.
  // https://github.com/moment/luxon/blob/master/docs/zones.md#system-zone-by-default
  return DateTime.fromISO(datetime, { zone: 'UTC' });
};

export const formatToDate = (dateTime: string, format = 'yyyy年MM月dd日'): string => {
  const date = DateTime.fromISO(dateTime, { zone: 'Asia/Tokyo' }).toFormat(
    format
  );
  return date == 'Invalid DateTime' ? '' : date;
};

export const formatToDateTime = (dateTime: string, format = 'yyyy年MM月dd日 HH時mm分'): string => {
  return DateTime.fromISO(dateTime, { zone: 'Asia/Tokyo' }).toFormat(
    format
  );
};
