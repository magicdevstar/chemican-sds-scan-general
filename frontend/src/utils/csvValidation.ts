import Papa, { ParseResult } from 'papaparse';
import chardet from 'chardet';
import iconv from 'iconv-lite';

export interface csvItem {
  ファイルの固有ID: string;
  PDFのファイル名: string;
  リスクアセスメント実施日: string;
  サプライヤーへの確認日: string;
  担当部署: string;
  タグ: string;
  製品コード: string;
}

interface parseData {
  data: csvItem[];
  error: [];
}

// Helper function to compare two sets
export const areSetsEqual = (set1: Set<string>, set2: Set<unknown>) => {
  if (set1.size !== set2.size) return false;
  for (const item of set1) {
    if (!set2.has(item)) return false;
  }
  return true;
};

export const fixStr = (str: string): string => {
  return str
    .replace(/[\u003F\uFFFD]{2,}/g, '\u3231') // ?? or �� → ㈱ (multiple ?/�)
    .replace(/[\u003F\uFFFD]/g, '\u3231') // Default: ? or � → ㈱
    .replace(/[\u2212\uFF0D]/g, '\u002D') // − or － → -
    .replace(/[\uFF1B\u003B]/g, '\uFF1B') // ; (U+003B) → ； (U+FF1B, full-width)
    .replace(/\s+/g, ' ') // Collapse multiple spaces
    .replace(/ _/g, '_') // Remove space before underscore
    .normalize('NFC') // Unicode normalization
    .trim();
};

export const isValidDateFormat = (dateString: string) => {
  // Regular expression to match YYYY-MM-DD, YYYY/MM/DD, or YYYY/M/D formats
  const dateRegex = /^\d{4}([-/])(0?[1-9]|1[0-2])\1(0?[1-9]|[12][0-9]|3[01])$/;

  // Test if the string matches the pattern
  if (!dateRegex.test(dateString)) {
    return false;
  }

  // Additional check for valid dates (like February 30th)
  const separator = dateString.includes('-') ? '-' : '/';
  const parts = dateString.split(separator);
  const year = parseInt(parts[0], 10);
  const month = parseInt(parts[1], 10);
  const day = parseInt(parts[2], 10);

  // Create a date object and check if components match
  const date = new Date(year, month - 1, day);
  return (
    date.getFullYear() === year &&
    date.getMonth() === month - 1 &&
    date.getDate() === day
  );
};

export const parseCSV = (file: File): Promise<csvItem[]> => {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = function (e) {
      const csvResult = e?.target?.result as ArrayBuffer;
      const uint8Array = new Uint8Array(csvResult);

      let detectedEncoding = chardet.detect(uint8Array);

      if (!detectedEncoding || detectedEncoding === 'ISO-8859-1') {
        detectedEncoding = 'UTF-8';
      }

      let decodedData = iconv.decode(Buffer.from(csvResult), detectedEncoding);
      if (decodedData.charCodeAt(0) === 0xfeff) {
        decodedData = decodedData.slice(1);
      }

      try {
        Papa.parse(decodedData, {
          header: true,
          skipEmptyLines: true,
          encoding: 'UTF-8',
          complete: function (results: ParseResult<parseData>) {
            const normalizedData = results.data.map((row) => {
              const normalizedRow = {} as csvItem;
              for (const [key, value] of Object.entries(row)) {
                normalizedRow[key as keyof csvItem] =
                  typeof value === 'string' ? value.normalize('NFC') : value;
              }
              return normalizedRow;
            });
            resolve(normalizedData);
          },
          error: function (error: Error) {
            reject(error);
          },
        });
      } catch (error) {
        reject(error);
      }
    };
    reader.onerror = function () {
      reject(new Error('Failed to read file'));
    };
    reader.readAsArrayBuffer(file);
  });
};

export const updateChangeDateType = (dateString: string | null) => {
  if (dateString) {
    const date = new Date(dateString);
    const changedDateString =
      date.getFullYear() +
      '-' +
      String(date.getMonth() + 1).padStart(2, '0') +
      '-' +
      String(date.getDate()).padStart(2, '0');

    return changedDateString;
  } else return null;
};

export const updateCSVFileDateFormatType = (csvDatas: csvItem[]) => {
  return csvDatas.map((data) => {
    let {
      リスクアセスメント実施日: risk_assess_date,
      サプライヤーへの確認日: supplier_confirmation_date,
    } = data;

    // Format リスクアセスメント実施日 if it exists and is not already in YYYY-MM-DD format
    if (risk_assess_date && !/^\d{4}-\d{2}-\d{2}$/.test(risk_assess_date)) {
      const date = new Date(risk_assess_date);
      risk_assess_date =
        date.getFullYear() +
        '-' +
        String(date.getMonth() + 1).padStart(2, '0') +
        '-' +
        String(date.getDate()).padStart(2, '0');
    }

    // Format サプライヤーへの確認日 if it exists and is not already in YYYY-MM-DD format
    if (
      supplier_confirmation_date &&
      !/^\d{4}-\d{2}-\d{2}$/.test(supplier_confirmation_date)
    ) {
      const date = new Date(supplier_confirmation_date);
      supplier_confirmation_date =
        date.getFullYear() +
        '-' +
        String(date.getMonth() + 1).padStart(2, '0') +
        '-' +
        String(date.getDate()).padStart(2, '0');
    }

    // Return the updated data object
    return {
      ...data,
      リスクアセスメント実施日: risk_assess_date,
      サプライヤーへの確認日: supplier_confirmation_date,
    };
  });
};
