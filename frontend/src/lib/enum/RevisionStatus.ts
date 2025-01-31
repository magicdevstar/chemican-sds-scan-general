import { formatToDate } from '@/utils/datetime';

export class RevisionStatus {
  private static readonly _values: RevisionStatus[] = [];

  static readonly OLD = {
    fill: '#808080',
    color: '#000',
    text: '旧版',
    showChip: true,
    getDescription: () => 'このSDSには改訂日の新しいものが登録されています',
  };
  static readonly NEED_REVISION = {
    fill: 'error',
    color: '#000',
    text: '要改訂',
    showChip: true,
    descriptionClass: 'body-2 error--text',
    getDescription: () =>
      '改訂日から5年以上が経過しています。サプライヤーに問い合わせて最新版のSDSを取得してください。',
    tooltip:
      '最新版のSDSをアップロードするか、サプライヤーへの確認日を最新の日付に更新すると改訂ステータスが更新されます。',
  };
  static readonly REVISED = {
    fill: '#008000',
    color: '#ffffff',
    text: '改訂済み',
    getDescription: (sds) => `${formatToDate(sds.revised_at)} 改訂`,
  };
  static readonly SUPPLIER_CONFIRMED = {
    fill: '#58d68d',
    color: '#000',
    text: '確認済み',
    getDescription: (sds) =>
      `${formatToDate(sds.supplier_confirmed_at)}にサプライヤーに確認済みです`,
  };
}
