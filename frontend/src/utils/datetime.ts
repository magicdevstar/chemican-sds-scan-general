import { DateTime } from 'luxon';
import { readUserLocale } from '@/store/main/getters';
import { store } from '@/store/index';

export const fromISO = (datetime: string) => {
  // If no zone set, default zone is system's local zone.
  // https://github.com/moment/luxon/blob/master/docs/zones.md#system-zone-by-default
  return DateTime.fromISO(datetime, { zone: 'UTC' });
};

export const now = () => {
  return DateTime.now();
};

export const latest = (...dateTimes: Parameters<typeof DateTime.max>) => {
  return DateTime.max(...dateTimes);
};

export const formatToDate = (
  dateTime: string | null,
  { zone = 'Asia/Tokyo' }: { zone?: string } = {}
): string => {
  if (!dateTime) {
    return '';
  }
  const locale = readUserLocale(store) || 'ja-JP';
  const options: Intl.DateTimeFormatOptions = {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
    timeZone: zone,
  };
  try {
    const date = fromISO(dateTime).setZone(zone);
    const formattedDate = new Intl.DateTimeFormat(locale, options).format(
      date.toJSDate()
    );
    return formattedDate;
  } catch (error) {
    return '';
  }
};

export const formatToDateTime = (
  dateTime: string,
  { zone = 'Asia/Tokyo' }: { zone?: string } = {}
): string => {
  const locale = readUserLocale(store) || 'ja-JP';
  const options: Intl.DateTimeFormatOptions = {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
    hour: 'numeric',
    minute: 'numeric',
    timeZone: zone,
  };
  try {
    const date = fromISO(dateTime).setZone(zone);
    const formattedDateTime = new Intl.DateTimeFormat(locale, options).format(
      date.toJSDate()
    );
    return formattedDateTime;
  } catch (error) {
    return '';
  }
};
