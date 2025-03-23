import { defineMessages } from '@/lib/i18n';

export default defineMessages({
  exportCharacterCode: 'エクスポート文字コード',
  exportDate: '定期エクスポート日時',
  exportFormat: 'エクスポート形式',
  exportType: 'エクスポート種別',
  exportFileFormat: 'ファイル形式',
  lastExecutionDate: '最終実行日時',
  nextScheduleDate: '次回実行予定日時',

  formatShiftJis: 'Shift-JIS (Windows推奨)',
  custom: 'カスタム',
  whatIsCustom: 'カスタムとは？',
  dataFormatCustomization: 'データ形式カスタマイズ',

  scheduledExportDate: '定期エクスポートの日時',
  recipient: '宛先受信者',
  recipientCc: 'CCに追加する受信者',

  cautionExportDate:
    'こちらで指定できる時間は、エクスポート処理の開始時間です。',
  cautionExportTiming:
    '実際にエクスポートファイルのリンクがメールで送信されるのは、処理がすべて完了した後になります。',
  cautionMacCc: '最大10名まで',

  exportTypeNormal: '標準',
  exportTypeCustom: 'カスタム',

  sundayFull: '日曜日',
  mondayFull: '月曜日',
  tuesdayFull: '火曜日',
  wednesdayFull: '水曜日',
  thursdayFull: '木曜日',
  fridayFull: '金曜日',
  saturdayFull: '土曜日',
  sundayShort: '日',
  mondayShort: '月',
  tuesdayShort: '火',
  wednesdayShort: '水',
  thursdayShort: '木',
  fridayShort: '金',
  saturdayShort: '土',

  datePostfix: '日',
  lastDay: '末日',

  everyDay: '毎日',
  everyWeek: '毎週',
  everyMonth: '毎月',

});
