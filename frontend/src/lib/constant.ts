export const MAX_FILE_SIZE = 10 * 1024 * 1024;

export enum MIME_TYPE {
  PDF = 'application/pdf',  
  DOC = 'application/msword',  
  DOCX = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',  
  DOCM = 'application/vnd.ms-word.document.macroEnabled.12',  
  XLSX = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',  
  XLSM = 'application/vnd.ms-excel.sheet.macroEnabled.12',  
  CSV = 'text/csv',  
  PPT = 'application/vnd.ms-powerpoint',  
  PPTX = 'application/vnd.openxmlformats-officedocument.presentationml.presentation',  
  PPTM = 'application/vnd.ms-powerpoint.presentation.macroEnabled.12',  
  JPG = 'image/jpeg',  
  JPEG = 'image/jpeg',  
  PNG = 'image/png',  
  TXT = 'text/plain'
}

export const passwordHintForLogin =
  '8文字以上の大小半角英数字記号(!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~)で入力してください';
export const passwordHint =
  '8文字以上かつ半角英大文字・半角英小文字・半角数字・記号(!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~)をそれぞれ最低1回以上使用してください';

// 上限下限が存在しない場合は、-1000000, 1000000を設定する
export const TEMPERATURE_MINIMUM = -1000000;
export const TEMPERATURE_MAXIMUM = 1000000;

export const MAX_LIMIT = 99999;
