import { DateTime } from 'luxon';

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
