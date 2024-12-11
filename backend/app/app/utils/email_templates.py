def generate_password_reset_email_content(user_name: str, reset_token: str, origin_url: str) -> str:
    return f"""
{user_name}様<br>
<br>
お世話になります。ケミカンです。<br>
<br>
下記URLよりパスワードの変更を行ってください。<br>
パスワード変更画面はこちらです。<br>
{origin_url}/#/reset-password?token={reset_token}<br>
<br>
URLの有効期限は24時間です。<br>
<br>
<br>
<br>
<br>
-----<br>
SDSのデータ化は簡単２ステップです。<br>
1. {origin_url}/#/login にログイン<br>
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
https://timerex.net/s/t-shimizu_3545_314c/20de3168<br>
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
お問い合わせ： https://support.chemican.com/hc/ja/requests/new<br>
===================================<br>
"""
