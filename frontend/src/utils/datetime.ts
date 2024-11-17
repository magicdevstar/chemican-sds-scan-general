import { DateTime } from 'luxon';

export const formatToDate = (dateTime: string): string => {
  const date = DateTime.fromISO(dateTime, { zone: 'Asia/Tokyo' }).toFormat(
    'yyyy年MM月dd日'
  );
  return date == 'Invalid DateTime' ? '' : date;
};

export const formatToDateTime = (dateTime: string): string => {
  return DateTime.fromISO(dateTime, { zone: 'Asia/Tokyo' }).toFormat(
    'yyyy年MM月dd日 HH時mm分'
  );
};
