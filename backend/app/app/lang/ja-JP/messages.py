locale = {
  'test': 'こんにちは世界',
  'login_expired': "ログインの有効期限が切れました。再度ログインをしてください",
  'invalid_token': "無効なトークンです。再度ログインをしてください",
  'user_not_found': "ユーザーが見つかりません",
  'inactive_user': "非アクティブユーザー",
  'not_company_user': "非アクティブユーザー",
  'not_user': "ユーザーではない",
  'not_allowed_ip': "ホワイトリストIPアドレスで設定しているIPアドレスとログイン時に使用しているIPアドレスが違う可能性がございます。管理者へ連絡をお願いいたします。",
  'unauthorized_role': "権限のない役割",
  'upload_limit_exceeded': "アップロード上限を超えています。",
  'bad_request': "リクエストが正常に完了しませんでした。",
  'encode_type_invalid': 'フィールド内の文字エンコードが無効です。',
  'wrong_department': "他部門のデータはダウンロードできません。",
  'tag_name_invalid': "タグ名が無効です。",
  'department_name_invalid':"部門名が無効です。",
  'sds_id_is_not_null': "SDS ID を null にすることはできません。",
  'sds_id_is_not_exist': "存在しないIDは不可",
  'sds_name_is_not_null': "SDS Name を null にすることはできません。",
  'sds_file_is_not_pdf': "拡張子が.pdfではありません",
  'sds_risk_assess_date_type': "リスクアセスメント実施日「YYYY-MM-DD」形式である必要があります。",
  'sds_supplier_confirmation_date_type': "サプライヤーへの確認日「YYYY-MM-DD」形式である必要があります。",
  'sds_tag_name_is_not_over_45': "タグ: 文字数制限：45文字",
  'sds_department_charator_issue': "部署名が無効です。部署名には日本語、アルファベット、数字等を使用してください（特殊文字等は文頭で使用できません）。",
  'sds_department_edit_user': "入力された部署が存在していません:",
  'pdf_download_plan_limit': "有償プラン契約のお客様のみご利用になれる機能です。お求めの場合は、ケミカンメニューバー右上の「お問い合わせ」からお問い合わせください。",
  'pdf_download_count_limit': "月間のダウンロード上限回数を超えました",
  'pdf_download_file_limit': "一度にダウンロード可能なSDSファイル数3,000件を超えています",
  'pdf_download_subject': "SDSデータの一括ダウンロードが完了しました",
  'tag_name_invalid': "タグ名が無効です。",  
  'department_name_invalid': "部署名が無効です。",
  'sds_department_non_edit': "自分が所属していない部署のSDSは編集できません。",
  'sds_id_is_not_null': "SDS IDは空にできません。",
  'sds_id_is_not_exist': "SDS IDに該当するSDSが存在しません。",
  'sds_name_is_not_null': "SDS名は空にできません。",
  'sds_file_is_not_pdf': "ファイルがpdfではありません。",
  'sds_tag_name_is_not_over_45': "タグ名は45文字以内で入力してください。",
  'sds_risk_assess_date_type': "リスクアセスメント実施日は'YYYY-MM-DD'形式である必要があります。",
  'sds_supplier_confirmation_date_type': "サプライヤーへの確認日は'YYYY-MM-DD'形式である必要があります。",
  'sds_department_charator_issue': "部署名には日本語、アルファベット、数字などを使用してください（文頭には特殊文字は使用できません）。",
  'sds_department_non_exist': "部署名が無効です。",
  'sds_department_edit_permison': "管理者以外は、他部署のSDSを編集することはできません。",
  'send_csv_download_email_subject': "[ケミカン]CSVファイルでのSDS一括編集が完了いたしました。",
  'send_csv_download_email_body': """
**{}様** <br/>
お世話になります。ケミカンです。<br/>
CSVファイルでのSDS一括編集が完了いたしました。<br/>
編集に成功したSDSの件数: {}件 <br/>
編集に失敗したSDSの件数: {}件 <br/>
SDS一覧から結果のご確認ができるようになっております。<br/>
※ このメールは ケミカン をご利用いただいているお客様に送信しています。<br/>
送信専用アドレスのため、ご返信いただいてもお返事ができません。<br/>
あらかじめご了承ください。<br/>
ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。<br/>
=================================== <br/>
株式会社ケミカン <br/>
〒104-0045 <br/>
東京都中央区築地 3-7-1 <br/>
会社ウェブサイト： https://chemican.net/ <br/>
ケミカンウェブサイト： https://sdsocr.com/ <br/>
お問い合わせ： <br/>
https://chemican.com/ja/contact <br/>
===================================
  """,
  'username_already_exists': "このユーザー名のユーザーはすでにシステムに存在しています。",
  'phone_already_used': "こちらの電話番号は既に別のアカウントに紐づけられています。別の番号をご利用いただくか、既存のアカウントにログインしてください。",
  'user_invitation_message': "[ケミカン]{}様からケミカンに招待されています",
  'hubspot_api_failure_user_invitation': "HubSpot APIの呼び出しに失敗しました\n処理: ユーザー招待\n企業名: {}\n企業ID: {}\nユーザーID: {}",
  'new_user_added_info': "新規ユーザーが追加されました\n企業名: {}\n氏名: {}\nEmail: {}\n部署名: {}\n役職: {}\n電話番号: {}\n権限: {}\nHubspot URL: {}",
  'user_deleted_info': "ユーザーが削除されました企業名: {}氏名: {}Email: {}",
  'hubspot_api_failure_csv_registration': "HubSpot APIの呼び出しに失敗しました\n処理: CSVユーザー一括登録\n企業名: {}\n企業ID: {}\nユーザーEmail: {}",
  'csv_registration_complete': "ユーザーのCSV一括登録が行われました\n企業名: {}\n企業ID: {}",
  'csv_registration_failure': "CSVアップロードによるユーザー作成に失敗しました.\n企業名: {}\nCompany ID: {}\nEmail: {}\n初期パスワード: {}\nアクティベーションリンク: {}",
  'upload_csv_file': "CSVファイルをアップロードしてください。",
  'duplicate_email_in_csv': "CSVファイル内に同じメールアドレスが存在します。{}",
  'already_registered_user': "{}行目: 既に登録されているユーザーです。",
  'user_to_update_not_found': "{}行目: 更新対象のユーザーが存在しません。",
  'invalid_role': "{}行目: 不正な権限です。",
  'invalid_role_name': "{}行目: 存在しない権限名が含まれています。",
  'invalid_department_name': "{}行目: 存在しない部署名が含まれています。",
  'unchanged_user_skipped': "{}行目: 更新対象のユーザー情報が変更されていないためスキップされました。",
  'description': "説明",
  'email_address': "メールアドレス",
  'export_type': "エクスポート種別",
  'family_name': "姓",
  'first_name': "名",
  'frequency': "頻度",
  'middle_name': "ミドルネーム",
  'name': "名前",
  'position': "役職",
  'phone_number': "電話番号",
  'role': "権限",
  'is_subscribe': "分析結果メール",
  'not_set_value': "{}が設定されていません。",
  'over_length': "{}の文字数が{}文字を超えています。",
  'over_cc_users': "CCに追加する受信者の数が{}件を超えています。",
  'over_max_create_export_settings': "作成可能な定期エクスポート設定数を超えています。",
  'invalid_parameter': "不正な{}です。",
  'invalid_properties': "{}行目: {}が不正です。",
  'error_message': "{}行目: {}",
  'error_invalid_subcribe_status': "「配信する」又は「配信しない」のいずれかを指定してください。",
  'csv_upload_summary': "全{}件中\n新規: {}件\n更新: {}件\n未変更のためスキップ{}件",
  'csv_upload_result': "{} がユーザーCSVアップロードを実行しました。{}",
  'send_pdf_download_email': """
    {}様<br>
    <br>
    お世話になります。ケミカンです。<br>
    SDSの一括ダウンロードが完了いたしました。<br>
    <br>
    以下のリンクをクリックしてダウンロードを完了してください。<br>
    <a href='{}'>こちらのリンク</a> をクリックして、ダウンロードをお願いいたします。<br>
    ※リンクの有効期限は72時間です。お早めにダウンロードをお願いいたします。<br>
    <br>
    ※このメールは ケミカン をご利用いただいているお客様に送信しています。<br>
    送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
    あらかじめご了承ください。<br>
    <br>
    ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。<br>
    ==========================================<br>
    株式会社ケミカン<br>
    〒104-0045<br>
    東京都中央区築地3-7-1<br>
    <br>
    会社ウェブサイト：https://chemican.net/<br>
    ケミカンウェブサイト：https://sdsocr.com/<br>
    お問い合わせ：https://chemican.com/ja/contact<br>
    =======================================<br>
    """,
  'registration_email': """
{last_name}様<br/>
<br/>
お世話になります。ケミカンです。<br/>
ケミカンは、SDSをアップロードするだけで、AI-OCRが自動でスキャンしデータ化するサービスです。<br/>
<br/>
<a href='{origin_url}/#/signup/activation?token={token}'>こちらのリンク</a>をクリックして、登録の完了をお願いいたします。<br/>
<br/>
URLの有効期限は24時間です。<br/>
初期パスワード: {password}<br/>
<br/>
上記リンクがクリックできない方は以下のURLから登録の完了をお願い致します。<br>
{origin_url}/#/signup/activation?token={token}<br>
<br/>
上記のアクティベーションリンクの有効期限が切れてしまった場合は、貴社のケミカン管理者の方にご連絡いただき、<a href='{activation_link}'>アクティベーションリンク</a>を再送付いただくようにご依頼いただけますと幸いです。<br/>
<br/>
ヘルプページ：<a href='{support_url}'>ログイン時エラーメッセージ一覧／対処法</a>もご参考にいただけますと幸いです。
<br/>
<br/>
<br/>
-----<br/>
SDSのデータ化は簡単２ステップです。<br/>
1. {origin_url}/#/login にログイン<br/>
2. データ化したいSDSをアップロード（無料プランは上限10件）<br/>
<br/>
ケミカンの詳しい使い方については、以下のリンクをご参照ください。<br/>
https://support.chemican.com/hc/ja<br/>
<br/>
なお、ケミカンは、AIがスキャンしたデータを専門スタッフが最終確認しております。<br/>
そのため、データ化完了までに5～7営業日ほどかかるケースがありますので、あらかじめご了承ください。<br/>
<br/>
ケミカンについて、オンラインで詳しくご説明することも可能です。<br/>
以下の日程調整ツールでご都合の良い日時を1つお選びください。<br/>
<br/>
https://b-book.run/@chemican_aeall<br/>
<br/>
どうぞよろしくお願いいたします。<br/>
<br/>
※ このメールは ケミカン をご利用いただいているお客様に送信しています。<br/>
送信専用アドレスのため、ご返信いただいてもお返事ができません。<br/>
<br/>
ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。<br/>
<br/>
===================================<br/>
株式会社ケミカン<br/>
〒104-0045<br/>
東京都中央区築地 3-7-1<br/>
<br/>
会社ウェブサイト： https://chemican.com/corporate<br/>
ケミカンウェブサイト： https://chemican.com<br/>
お問い合わせ： https://chemican.com/contact<br/>
===================================<br/>
  """,
  'duplicate_department': "同名の部署がすでに存在します",
  'department_delete_error': "部署に紐づくユーザーまたはSDSがあるため削除できません",
  'already_registered_ip': "このIPアドレスは既に登録されています。",
  'first_ip_mismatch': "最初に登録するIPアドレスは、現在のIPアドレスと同じにしてください。",
  'hubspot_sds_upload_failure': "HubSpot APIの呼び出しに失敗しました\n処理: SDSアップロード\n企業名: {}\n企業ID: {}\nSDS IDs: {}",
  'sds_upload_success': "SDSがアップロードされました\n企業名: {}\n契約プラン: {}\nアップロードした件数: {}件\n氏名: {}\nHubspot URL: {}",
  'data_analysis_deletion_error': "分析中のデータは削除できません",
  'uploaded_sds': "\nアップロードされたSDS:",
  'success_message': "成功",
  'processing_error': "処理中にエラーが発生しました。時間を置いて再度実行してください。",
  'incomplete_analysis_export_error': "分析完了していないデータはエクスポートできません",
  'analysis_complete_not_included_error': "フィルターに分析完了が含まれていません",
  'invalid_file_format': "無効なファイル形式です。",
  'character_code_required_csv': "通常のcsvエクスポートタイプでは文字コードが必要です。",
  'character_code_required_simple_export': "簡易エクスポートタイプの場合は文字コードが必要です。",
  'invalid_export_type': "無効なエクスポート種別です。",
  'long_tag_name_error': "タグ名が長すぎます。最大文字数は45文字です。",
  'existing_tag_error': "このタグ名のタグはすでにシステムに存在しています。",
  'internal_server_error': "内部サーバーエラー。",
  'nonexistent_tag_error': "このタグはデータベースに存在しません。",
  'not_authenticated_error': "未認証",
  'checklist_creation_requested': "チェックリストの作成リクエストがありました\n企業名: {}\n氏名: {}\nEmail: {}\n部署名: {}\n役職: {}\n電話番号: {}\nHubspot URL: {}\n\nリスト名: {}\n詳細: {}\n対象法令/細則: {}",
  'recaptcha_failed_error': "無効またはreCAPTCHAに失敗しました。もう一度お試しください。",
  'hubspot_api_call_failed': "HubSpot APIの呼び出しに失敗しました\n処理: 資料請求(JA)\n企業名: {}\n問い合わせした人:{} {}",
  'services_materials_inquiry': "資料請求がありました\n企業名: {}\n氏名: {}\nEmail: {}\n部署名: {}\n役職: {}\n電話番号: {}\nHubspot URL: {}",
  'chemican_materials_overview': "【資料送付】3分でわかるケミカンSDS管理",
  'product_code_already_exists': "製品コードに重複があります.",
  'chemican_overview_materials_email': """

  {}様<br>
  <br>
  お世話になります。<br>
  ケミカンです。<br>
  <br>
  この度は、ケミカンSDS管理の概要資料をダウンロードいただき誠にありがとうございます。<br>
  <br>
  以下より資料をダウンロードいただければと思います。<br>
  {}<br>
  <br>
  またケミカンSDS管理は、無料トライアルを提供しております。<br>
  以下よりご登録いただくと、SDS10件のデータ化をお試しいただけます。<br>
  <br>
  ▼無料トライアルを試す▼<br>
  <a href="{}/ja/signup" target="_blank">{}/ja/signup</a><br>
  <br>
  -----<br>
  <br>
  ケミカンSDS管理の詳しい使い方については、以下のリンクをご参照ください。<br>
  <a href="https://support.chemican.com/hc/ja" target="_blank">https://support.chemican.com/hc/ja</a><br>
  <br>
  なお本製品は、AIがスキャンしたデータを専門スタッフが最終確認しております。<br>
  そのため、データ化完了までに5～7営業日ほどかかるケースがありますので、あらかじめご了承ください。<br>
  <br>
  ケミカンについて、オンラインで詳しくご説明することも可能です。<br>
  以下の日程調整ツールでご都合の良い日時を1つお選びください。<br>
  <a href="https://b-book.run/@chemican_aeall" target="_blank">https://b-book.run/@chemican_aeall</a><br>
  <br>
  どうぞよろしくお願いいたします。<br>
  <br>
  ※ このメールは ケミカン をご利用いただいているお客様に送信しています。<br>
  送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
  <br>
  ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。<br>
  <br>
 
 ===================================<br>
 
 株式会社ケミカン<br>
 
 〒104-0045<br>
 
 東京都中央区築地 3-7-1<br>
 
 <br>
 
 会社ウェブサイト： https://chemican.com/corporate<br>
 
 ケミカンウェブサイト： https://chemican.com<br>
 
 お問い合わせ： https://chemican.com/contact<br>
 
 ===================================<br>
 

  """,
  'chemican_inquiry_response': "ケミカンに関するお問い合わせ",
  'chemican_inquiry_followup_email': """

{}様<br>

<br>

お世話になっております。<br>
先日、当社のウェブサイトを通じてChemican（安全データシートのAI-OCR）に関するお問い合わせをいただきました。<br>
そのため、個別にご連絡を差し上げ、さらに詳しい情報を提供し、ご質問にお答えできればと思います。<br>

<br>

当社は、正確なデータ抽出と規制違反の可能性を特定する優位性に誇りを持っております。<br>

Chemicanの機能についてさらに詳しくご説明し、ご質問にもお答えできることを楽しみにしています。<br>

ご都合の良い時間に、15分程度のオンラインミーティングを調整させていただければと思います。<br>以下のリンクからご都合の良い日時をお選びください。<br>

https://calendly.com/chemican_schedule/60min<br>

<br>

お客様に最適なソリューションを提供できることを楽しみにしております。<br>

どうぞよろしくお願いいたします。<br>

敬具<br>

<br>

---<br>

清水 俊博<br>

代表取締役<br>

株式会社ケミカン<br>

t-shimizu@chemican.com<br>

  """,
  'login_failed_invalid_credentials': "ログインに失敗しました。メールアドレスまたはパスワードを再度ご確認ください。",
  'login_failed_incomplete_registration': "アカウント登録が未完了であるためログインができません。「[ケミカン]アカウントの登録完了をお願いします」というメールを開き、アカウント登録を完了してください。",
  'login_failed_user_not_found': "このユーザー名を持つユーザーはシステムに存在しません。",
  'password_reset_request': "[ケミカン]パスワードのリセット - {}様",
  'password_reset_email': """
{}様<br>
<br>
お世話になります。ケミカンです。<br>
<br>
<a href='{}/#/reset-password?token={}'>こちらのリンク</a>よりパスワードの変更を行ってください。<br>
<br>
URLの有効期限は24時間です。<br>
<br>
<br>
-----<br>
SDSのデータ化は簡単2ステップです。<br>
1. {}/#/login にログイン<br>
2. データ化したいSDSをアップロード（無料プランは上限10件）<br>
<br>
ケミカンの詳しい使い方については、以下のリンクをご参照ください。<br>
https://support.chemican.com/hc/ja<br>
<br>
なお、ケミカンは、AIがスキャンしたデータを専門スタッフが最終確認しております。<br>
そのため、データ化完了までに5～7営業日ほどかかるケースがありますので、あらかじめご了承ください。<br>
<br>
ケミカンについて、オンラインで詳しくご説明することも可能です。<br>
以下の日程調整ツールでご都合の良い日時を1つお選びください。<br>
<br>
https://b-book.run/@chemican_aeall<br>
<br>
どうぞよろしくお願いいたします。<br>
<br>
※ このメールは ケミカン をご利用いただいているお客様に送信しています。<br>
送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
<br>
ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。<br>
<br>
===================================<br>
株式会社ケミカン<br>
〒104-0045<br>
東京都中央区築地 3-7-1<br>
<br>
会社ウェブサイト： https://chemican.com/corporate<br>
ケミカンウェブサイト： https://chemican.com<br>
お問い合わせ： https://chemican.com/contact<br>
===================================  <br>
""",
  'password_update_success': "パスワードは正常に更新されました",
  'account_registration_incomplete': "[ケミカン]アカウントの登録完了をお願いします - {}様",
  'account_registration_activation_email': """
 
 {last_name}様<br>
 
 <br>
 
 お世話になります。<br>
 
 この度はケミカンにご登録いただきありがとうございます。<br>
 
 <a href='{origin_url}/#/signup/activation?token={token}'>こちらのリンク</a>をクリックして、登録の完了をお願いいたします。<br>
 
 <br>
 
 URLの有効期限は24時間です。<br>
 
 <br>

 <br>
 
 初期パスワード: {password}

 <br>

 <br>
 URLの有効期限は24時間です。<br>
 上記リンクがクリックできない方は以下のURLから登録の完了をお願い致します。<br>
 {origin_url}/#/signup/activation?token={token}<br>
 <br>

 <br>
 上記のアクティベーションリンクの有効期限が切れてしまった場合は、貴社のケミカン管理者の方にご連絡いただき、<a href='{activation_link}'>アクティベーションリンク</a>を再送付いただくようにご依頼いただけますと幸いです。
 <br>
 ヘルプページ：<a href='{support_url}'>ログイン時エラーメッセージ一覧／対処法</a>もご参考にいただけますと幸いです。
 <br>
 ※ このメールは ケミカン をご利用いただいているお客様に送信しています。<br>
 送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
 <br>
 ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。<br>
 <br>
 ===================================<br>
 
 株式会社ケミカン<br>
 
 〒104-0045<br>
 
 東京都中央区築地 3-7-1<br>
 
 <br>
 
 会社ウェブサイト： https://chemican.com/corporate<br>
 
 ケミカンウェブサイト： https://chemican.com<br>
 
 お問い合わせ： https://chemican.com/contact<br>
 
 ===================================<br>
 
  """,
  'token_mismatch_error': "トークン不一致です",
  'emails_sent_count': "{}件のメールを送信しました",
  'account_deleted_notification': "[ケミカン]アカウントを削除しました - {}様",
  'account_deleted_email': """
 
 {}様<br>
 
 <br>
 
 お世話になります。<br>
 
 この度はケミカンにご登録いただきありがとうございました。<br>
 
 {}日以内に登録が完了しなかったため、アカウントを削除いたしました。<br>
 
 <br>
 
 再度ご利用いただく場合は、ご自身で登録された場合は、以下のURLから新規登録してください。<br>
 
 ご招待を受けて登録された場合は、招待者へ再度招待頂く様にご依頼ください。<br>
 
 {}/#/signup
 
 <br>
 
 ※ このメールは ケミカン をご利用いただいているお客様に送信しています。<br>
 
 送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
 
 <br>
 
 ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。<br>
 
 <br>
 
 ===================================<br>
 
 株式会社ケミカン<br>
 
 〒104-0045<br>
 
 東京都中央区築地 3-7-1<br>
 
 <br>
 
 会社ウェブサイト： https://chemican.com/corporate<br>
 
 ケミカンウェブサイト： https://chemican.com<br>
 
 お問い合わせ： https://chemican.com/contact<br>
 
 ===================================<br>
 
  """,
  'users_deleted_count': "{}件のユーザーを削除しました",
  'incorrect_request': "不正なリクエストです",
  'company_mismatch_error': "企業が一致しません",
  'status_not_available_for_request': "リクエストできないステータスです",
  'account_registration_reminder': "[ケミカン]アカウントの登録完了をお願いします - {}様",
  'account_registration_reminder_email': """
 {last_name}様<br>
 <br>
 お世話になります。<br>
 この度はケミカンにご登録いただきありがとうございます。<br>
 <a href='{origin_url}/#/signup/activation?token={token}'>こちらのリンク</a>をクリックして、登録の完了をお願いいたします。<br>
 URLの有効期限は24時間です。<br>
 <br>
 初期パスワード: {password}<br>
 <br>
 上記リンクがクリックできない方は以下のURLから登録の完了をお願い致します。<br>
 {origin_url}/#/signup/activation?token={token}<br>
 <br>
 <br/>
 上記のアクティベーションリンクの有効期限が切れてしまった場合は、貴社のケミカン管理者の方にご連絡いただき、<a href='{activation_link}'>アクティベーションリンク</a>を再送付いただくようにご依頼いただけますと幸いです。<br/>
 <br/>
 ヘルプページ：<a href='{support_url}'>ログイン時エラーメッセージ一覧／対処法</a>もご参考にいただけますと幸いです。
 <br/>
 <br>
 ===================================<br>
 株式会社ケミカン<br>
 〒104-0045<br>
 東京都中央区築地 3-7-1<br>
 <br>
 会社ウェブサイト： https://chemican.com/corporate<br>
 ケミカンウェブサイト： https://chemican.com<br>
 お問い合わせ： https://chemican.com/contact<br>
 ===================================<br>
  """,
  'incorrect_token': "不正なトークンです",
  'token_expired_retry_registration': "トークンの有効期限が切れています。再度アカウント登録完了メールを送信してください。",
  'account_registration_completed': "[ケミカン] 登録が完了しました - {}様",
  'account_registration_completed_email': """
 
 {}様<br>
 
 <br>
 
 お世話になります。<br>
 
 ケミカンのご登録が完了いたしました。<br>
 
 SDSは10件までなら無料でデータ化できます。<br>
 
 ログインして、ぜひSDSをスキャンしてみてください。<br>
 
 <br>
 
 ——<br>
 
 ログイン画面はこちらです。<br>
 
 {}/#/login<br>
 
 <br>
 
 ログインメールアドレスはこちらです。<br>
 
 {}<br>
 
 <br>
 
 ログインパスワードは、お客様が設定されたパスワードまたは招待メールに記載されております。<br>
 
 ——<br> 
 <br>
 
 <br>
 
 <br>
 
 <br>
 
 SDSのデータ化は簡単２ステップです。<br>
 
 1. {}/#/login にログイン<br>
 
 2. データ化したいSDSをアップロード（無料プランは上限10件）<br>
 
 <br>
 
 ケミカンの詳しい使い方については、以下のリンクをご参照ください。<br>
 
 https://support.chemican.com/hc/ja<br>
 
 <br>
 
 なお、ケミカンは、AIがスキャンしたデータを専門スタッフが最終確認しております。<br>
 
 そのため、データ化完了までに5～7営業日ほどかかるケースがありますので、あらかじめご了承ください。<br>
 
 <br>
 
 ケミカンについて、オンラインで詳しくご説明することも可能です。<br>
 
 以下の日程調整ツールでご都合の良い日時を1つお選びください。<br>
 
 <br>
 
 https://b-book.run/@chemican_aeall<br>
 
 <br>
 
 どうぞよろしくお願いいたします。<br>
 
 <br>
 
 ※ このメールは ケミカン をご利用いただいているお客様に送信しています。<br>
 
 送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
 
 <br>
 
 ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。<br>
 
 <br>
 
 ===================================<br>
 
 株式会社ケミカン<br>
 
 〒104-0045<br>
 
 東京都中央区築地 3-7-1<br>
 
 <br>
 
 会社ウェブサイト： https://chemican.com/corporate<br>
 
 ケミカンウェブサイト： https://chemican.com<br>
 
 お問い合わせ： https://chemican.com/contact<br>
 
 ===================================<br>
 
  """,
  'contact_inquiry_confirmation_email_attachment': "- 添付ファイル: {}件を受け付けました<br>",
  'contact_inquiry_confirmation_email_attachment_none': "- 添付ファイル: なし<br>",
  'contact_inquiry_confirmation_email_subject': "[ケミカン]お問い合わせを承りました - {}様",
  'contact_inquiry_confirmation_email_body': """
{} {}様
<br>
お世話になります。<br>
以下の内容で問い合わせを承りました。<br>
<br>
- お名前: {} {}<br>
- 会社名: {}<br>
- メールアドレス: {}<br>
- 電話番号: {}<br>
- 件名: {}<br>
- 問い合わせ内容: {}<br>
{}
<br>
どうぞよろしくお願いいたします。<br>
<br>
※ 送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
<br>
ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。<br>
<br>
===================================<br>
株式会社ケミカン<br>
〒104-0045<br>
東京都中央区築地 3-7-1<br>
<br>
会社ウェブサイト： https://chemican.com/ja/corporate<br>
ケミカンウェブサイト： https://chemican.com/ja<br>
お問い合わせ： https://chemican.com/ja/contact<br>
===================================<br>
""",
  'search_criteria_already_exists': "同名のマイフィルターがすでに存在します。",
}
