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
});
