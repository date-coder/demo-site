# -*- coding: utf-8 -*-
"""全ページの本文・メタ情報。文言の修正は基本ここで行います。"""
from config import BIZ, BASE_URL  # noqa

A = BIZ["area_main"]   # 千歳烏山
S = BIZ["area_sub"]    # 仙川

def page_hero(en, title, sub=""):
    sub_html = f"<p>{sub}</p>" if sub else ""
    return f'''<section class="page-hero"><div class="container">
  <span class="lead-en">{en}</span>
  <h1>{title}</h1>{sub_html}
</div></section>'''

# 強み（売主メリット）データ —— 複数ページで使用
STRENGTHS = [
    ("VR内見", "内見のハードルを下げ、購入希望者を増やす",
     "360°のVRで、遠方・多忙な購入希望者にも事前に物件の魅力が伝わります。内見前の「温度」が上がるため、内見数と申込みの確度が高まり、結果として早期成約・価格維持につながります。"),
    ("ホームステージング", "第一印象を最大化し、高く・早く売る",
     "家具やインテリアで生活感を整え、写真と内見の第一印象を底上げします。「ここに住みたい」という感情を引き出すことが、値引きを防ぎ高値で売る一番の近道です。"),
    ("インスペクション（建物状況調査）", "不安を消し、値引き交渉の口実を与えない",
     "専門家が建物のコンディションを事前に可視化。購入者の不安と引渡し後のトラブルを減らし、「念のため安く」という値引き交渉を未然に防ぎます。"),
    ("住み替え提案", "売りと買いを一体設計し、リスクを抑える",
     "売却と購入のスケジュールを一体で設計。二重ローンや仮住まいといった住み替え特有のリスクを抑え、無理のない住み替えを実現します。"),
    ("相続のご相談", "相続不動産の「どうしたら」を整理する",
     "提携の税理士・司法書士と連携し、相続登記・遺産分割・税金の論点を整理。感情的にも実務的にも難しい相続不動産の売却を、落ち着いて進められます。"),
    ("リフォーム・リノベ提案", "直すか・そのままか、費用対効果で判断",
     "「直して売る」「現況で売る」を費用対効果でシミュレーション。やみくもなリフォームを避け、売却の手取りが最大になる方法をご提案します。"),
    ("住宅ローン相談", "資金計画まで、FPとして伴走",
     "FP2級として、買い替え時のローン審査・返済計画・諸費用までトータルでアドバイス。「売れたはいいが次が買えない」を防ぎます。"),
    ("買取保証", "「売れ残る不安」をなくす安全網",
     "一定期間内に売れない場合は当社グループが買い取る「買取保証」をご用意。住み替えの期限が決まっている方でも、確実なスケジュールで動けます。"),
]

def strengths_cards(limit=None):
    items = STRENGTHS[:limit] if limit else STRENGTHS
    cards = []
    for i, (name, head, body) in enumerate(items, 1):
        cards.append(f'''<div class="card">
      <div class="card__icon">{i:02d}</div>
      <h3>{name}</h3>
      <p style="color:var(--color-accent);font-weight:700;margin:.2rem 0 .6rem;">{head}</p>
      <p style="font-size:.92rem;color:var(--color-ink-soft);margin:0;">{body}</p>
    </div>''')
    return "\n".join(cards)

PAGES = []

# ====================================================================
# 1. トップページ
# ====================================================================
PAGES.append({
  "path": "index.html",
  "title": f"{A}の不動産売却・無料査定",
  "desc": f"{A}・{S}（京王線）の不動産売却なら、売却専門エージェントのデイズ不動産へ。大手仲介10年・延べ1000件超の経験を持つ宅地建物取引士が、無料査定から引渡しまで伴走します。VR内見・ホームステージング・買取保証で、高く・早く・安心の売却を。",
  "crumbs": [("ホーム", None)],
  "cta": True,
  "body": f'''
<section class="hero"><div class="container">
  <div class="hero__inner">
    <div class="hero__copy">
      <span class="hero__area-tag">{A} ・ {S}（京王線）専門</span>
      <h1 class="hero__title">{A}の不動産売却を、<br><em>「高く・早く・安心」</em>へ。</h1>
      <p class="hero__sub">大手仲介で10年、延べ1,000件以上の取引に関わってきた宅地建物取引士が、査定から引渡しまで一貫して担当します。物件カタログではなく、あなたの売却の「最適解」をご提案する売却専門のエージェントです。</p>
      <div class="hero__actions">
        <a class="btn btn--primary btn--lg" href="/satei/">無料査定を依頼する</a>
        <a class="btn btn--outline btn--lg" href="/sell/">売却をお考えの方へ</a>
      </div>
    </div>
    <figure class="hero__figure">
      <img src="/assets/img/hero.svg" alt="{A}の街並みイメージ（差し替え予定）" width="800" height="600">
      <span class="hero__badge">大手仲介<strong>10</strong>年<br>延べ<strong>1,000</strong>件超の実績</span>
    </figure>
  </div>
</div></section>

<section class="section"><div class="container">
  <div class="section__head">
    <span class="lead-en">WHO WE ARE</span>
    <h2 class="section__title">{A}という、ひとつの町に集中する不動産屋です。</h2>
    <p class="section__desc">「東京都の不動産」ではありません。{A}と{S}、京王線のこのエリアだけを見続けるからこそ、相場観・管理状況・学区の評判まで、地に足のついた一次情報でご提案できます。</p>
  </div>
  <div class="grid grid--3">
    <div class="card"><div class="card__icon">①</div><h3>査定でわかる、適正価格</h3><p style="font-size:.92rem;color:var(--color-ink-soft);">机上査定なら最短当日。{A}の直近成約事例をもとに、根拠のある価格レンジをお出しします。</p><p style="margin:0;"><a href="/satei/">無料査定について →</a></p></div>
    <div class="card"><div class="card__icon">②</div><h3>{A}の一次情報</h3><p style="font-size:.92rem;color:var(--color-ink-soft);">大手が書けない、建物ごとの管理状況や学区・周辺環境のリアル。資産価値を見極める材料を公開します。</p><p style="margin:0;"><a href="/area/">エリア情報を見る →</a></p></div>
    <div class="card"><div class="card__icon">③</div><h3>担当する「人」が見える</h3><p style="font-size:.92rem;color:var(--color-ink-soft);">窓口も実務も、代表の{BIZ['rep']}が一貫担当。経歴・資格・考え方をすべて公開しています。</p><p style="margin:0;"><a href="/agent/">運営者を見る →</a></p></div>
  </div>
</div></section>

<section class="section section--warm"><div class="container">
  <div class="profile">
    <div class="profile__photo">
      <img src="/assets/img/agent.svg" alt="デイズ不動産 代表 {BIZ['rep']}（差し替え予定）" width="600" height="720">
      <p class="profile__caption">※ 顔写真は差し替え予定です。</p>
    </div>
    <div>
      <span class="lead-en" style="color:var(--color-accent);letter-spacing:.2em;font-family:var(--font-serif);">YOUR AGENT</span>
      <h2 style="margin:.4rem 0 1rem;">「{A}のことなら、この人」と<br>言われる存在でありたい。</h2>
      <p>はじめまして、デイズ不動産の{BIZ['rep']}です。大手仲介会社で10年、延べ1,000件以上の取引に携わってきました。会社の看板ではなく、ひとりのエージェントとして、{A}・{S}のお客様の売却に正面から向き合うために、{BIZ['company']}と提携して独立しました。</p>
      <ul class="cred-list">
        <li><span class="label">保有資格</span><span>宅地建物取引士／ファイナンシャル・プランナー2級／相続診断士</span></li>
        <li><span class="label">経歴</span><span>大手仲介10年・延べ1,000件以上の取引に関与</span></li>
        <li><span class="label">取引実績</span><span>{S}のマンション10件／{A}のマンション20件 ほか</span></li>
      </ul>
      <a class="btn btn--outline" href="/agent/">プロフィールを詳しく見る</a>
    </div>
  </div>
</div></section>

<section class="section"><div class="container">
  <div class="section__head">
    <span class="lead-en">OUR STRENGTHS</span>
    <h2 class="section__title">「高く・早く・安心して売れる」理由</h2>
    <p class="section__desc">サービスの説明ではなく、売主であるあなたにとってのメリットでお話しします。</p>
  </div>
  <div class="grid grid--3">
{strengths_cards(6)}
  </div>
  <div class="center-actions"><a class="btn btn--outline" href="/reasons/">選ばれる理由をすべて見る</a></div>
</div></section>

<section class="section section--warm"><div class="container">
  <div class="section__head">
    <span class="lead-en">FLOW</span>
    <h2 class="section__title">売却は、たった4ステップ。</h2>
  </div>
  <div class="grid grid--2" style="max-width:760px;margin-inline:auto;">
    <div class="card"><h3>1. 無料査定・ご相談</h3><p style="margin:0;font-size:.92rem;color:var(--color-ink-soft);">机上査定は最短当日。「まだ売ると決めていない」段階のご相談も歓迎です。</p></div>
    <div class="card"><h3>2. 媒介契約</h3><p style="margin:0;font-size:.92rem;color:var(--color-ink-soft);">販売戦略にご納得いただいてから契約。無理な囲い込みはしません。</p></div>
    <div class="card"><h3>3. 販売活動</h3><p style="margin:0;font-size:.92rem;color:var(--color-ink-soft);">VR内見・ホームステージング等で魅力を最大化し、購入者を集めます。</p></div>
    <div class="card"><h3>4. 契約・引渡し</h3><p style="margin:0;font-size:.92rem;color:var(--color-ink-soft);">条件交渉から決済・引渡しまで、宅建士が責任を持って進めます。</p></div>
  </div>
  <div class="center-actions"><a class="btn btn--outline" href="/sell/flow/">売却の流れを詳しく見る</a></div>
</div></section>
'''
})

# ====================================================================
# 2. 無料査定依頼（最大のコンバージョン地点）
# ====================================================================
SATEI_FORM = f'''
<ul class="assurance">
  <li>査定は完全無料</li><li>秘密厳守</li><li>しつこい営業なし</li><li>机上査定は最短当日</li>
</ul>
<form class="form" data-validate novalidate>
  <!-- 送信先（フォームサービス等）を後で設定 -->
  <!-- 例: <form action="https://formサービスのURL" method="POST"> に置き換え、JSのデモ送信処理を外してください -->
  <div class="form-success" role="status">送信ありがとうございます。内容を確認し、{BIZ['rep']}より2営業日以内にご連絡いたします。（これはデモ表示です／実際の送信先は未設定です）</div>

  <div class="form__row">
    <label>査定方法をお選びください <span class="req">必須</span></label>
    <div class="radio-group">
      <label class="radio-card"><input type="radio" name="satei_type" value="机上査定" required> <strong>机上査定（簡易）</strong><small>過去事例から概算を算出。最短当日・訪問なし。まずはこちら。</small></label>
      <label class="radio-card"><input type="radio" name="satei_type" value="訪問査定"> <strong>訪問査定（詳細）</strong><small>現地を確認し精度の高い価格を提示。売却の意思が固まった方に。</small></label>
    </div>
    <p class="error-msg">査定方法を選択してください。</p>
  </div>

  <div class="form__row">
    <label for="ptype">物件種別 <span class="req">必須</span></label>
    <select id="ptype" name="ptype" required>
      <option value="">選択してください</option>
      <option>マンション</option><option>一戸建て</option><option>土地</option><option>その他</option>
    </select>
    <p class="error-msg">物件種別を選択してください。</p>
  </div>

  <div class="form__row">
    <label for="addr">物件の所在地（住所・建物名） <span class="req">必須</span></label>
    <input type="text" id="addr" name="addr" placeholder="例：世田谷区南烏山 ○○マンション" required>
    <p class="error-msg">物件の所在地をご入力ください。</p>
  </div>

  <div class="form__row">
    <label for="name">お名前 <span class="req">必須</span></label>
    <input type="text" id="name" name="name" placeholder="例：山田 太郎" required>
    <p class="error-msg">お名前をご入力ください。</p>
  </div>

  <div class="form__row">
    <label for="email">メールアドレス <span class="req">必須</span></label>
    <input type="email" id="email" name="email" placeholder="例：taro@example.com" required>
    <p class="error-msg">正しいメールアドレスをご入力ください。</p>
  </div>

  <div class="form__row">
    <label for="tel">電話番号 <span class="opt">任意</span></label>
    <input type="tel" id="tel" name="tel" placeholder="例：080-0000-0000">
  </div>

  <div class="form__row">
    <label for="msg">ご相談内容・ご質問 <span class="opt">任意</span></label>
    <textarea id="msg" name="msg" rows="4" placeholder="売却理由、ご希望時期、住み替えの有無など、何でもご記入ください。"></textarea>
  </div>

  <div class="form__row">
    <label class="form__note" style="display:flex;gap:.6rem;align-items:flex-start;font-weight:400;color:var(--color-ink);">
      <input type="checkbox" name="agree" required style="width:auto;margin-top:.4rem;">
      <span><a href="/privacy/" target="_blank" rel="noopener">プライバシーポリシー</a>に同意のうえ送信します <span class="req">必須</span></span>
    </label>
    <p class="error-msg">プライバシーポリシーへの同意が必要です。</p>
  </div>

  <button type="submit" class="btn btn--primary btn--lg btn--block">この内容で無料査定を依頼する</button>
  <p class="form__note" style="text-align:center;margin-top:1rem;">送信後、内容を確認し2営業日以内にご連絡します。お急ぎの方はお電話（{BIZ['tel']}）でも承ります。</p>
</form>
'''

PAGES.append({
  "path": "satei/index.html",
  "title": f"無料査定依頼｜{A}の不動産をいくらで売れるか調べる",
  "desc": f"{A}・{S}の不動産の無料査定依頼ページ。机上査定（最短当日）・訪問査定をお選びいただけます。査定は無料・秘密厳守・しつこい営業なし。宅地建物取引士が根拠ある価格をご提示します。",
  "crumbs": [("ホーム", "/"), ("無料査定依頼", None)],
  "cta": False,
  "body": page_hero("FREE ASSESSMENT", "無料査定依頼", f"{A}の不動産、いくらで売れる？ まずは無料でお調べします。") + f'''
<section class="section"><div class="container narrow">
  <p class="lead text-center">「そろそろ売ろうか」「いくらになるか知りたいだけ」——どの段階のご相談でも構いません。{A}・{S}の直近の成約事例をもとに、宅地建物取引士が根拠ある価格レンジをご提示します。査定結果だけ受け取って、検討を続けていただいてかまいません。</p>
  {SATEI_FORM}
</div></section>
'''
})

# ====================================================================
# 3. 売却をお考えの方へ
# ====================================================================
PAGES.append({
  "path": "sell/index.html",
  "title": f"{A}で不動産売却をお考えの方へ",
  "desc": f"{A}・{S}で不動産の売却をお考えの方へ。「いくらで売れる？」「いつ売るべき？」「住み替えは？」——売却の不安に、大手仲介10年の経験を持つ宅地建物取引士が先回りでお答えします。",
  "crumbs": [("ホーム", "/"), ("売却をお考えの方へ", None)],
  "body": page_hero("FOR SELLERS", "売却をお考えの方へ", "売却の「わからない・不安」に、先回りでお答えします。") + f'''
<section class="section"><div class="container narrow prose">
  <p class="lead">不動産の売却は、多くの方にとって一生に一度か二度の経験です。「何から始めれば？」「損をしたくない」——その不安は当然のもの。デイズ不動産は、{A}・{S}に絞った売却専門のエージェントとして、あなたの疑問に一つずつお答えします。</p>

  <h2>こんなお悩み、ありませんか？</h2>
  <div class="grid grid--2" style="margin-bottom:2rem;">
    <div class="callout" style="margin:0;"><strong>Q. いくらで売れるのか分からない</strong><br>→ {A}の直近成約事例をもとに、根拠ある価格レンジを無料でご提示します。まずは机上査定（最短当日）から。</div>
    <div class="callout" style="margin:0;"><strong>Q. 売り出して本当に売れるか不安</strong><br>→ VR内見・ホームステージングで購入者を集め、万一に備えた「買取保証」もご用意。売れ残りの不安に手を打てます。</div>
    <div class="callout" style="margin:0;"><strong>Q. 住み替え先と二重ローンが心配</strong><br>→ 売りと買いの段取りを一体で設計。FP2級として資金計画までご相談に乗ります。</div>
    <div class="callout" style="margin:0;"><strong>Q. 相続した家をどうすれば…</strong><br>→ 提携の税理士・司法書士と連携し、登記・分割・税金を整理。落ち着いて売却を進められます。</div>
  </div>

  <h2>「高く・早く・安心」して売るために、私たちがすること</h2>
  <p>不動産は、ただ広告を出せば高く売れるものではありません。第一印象の作り込み、購入者の不安の解消、そして適正な価格設定。この3つを丁寧に積み上げることが、結果として「高く・早く」につながります。</p>
  <ul>
    <li><strong>第一印象を最大化</strong>：ホームステージングとVR内見で、購入希望者の「ここに住みたい」を引き出します。</li>
    <li><strong>不安を消す</strong>：インスペクション（建物状況調査）で建物の状態を可視化し、値引き交渉の口実を与えません。</li>
    <li><strong>適正価格で出す</strong>：高すぎる価格は売れ残りの、安すぎる価格は機会損失のもと。一次情報に基づく適正価格でスタートします。</li>
  </ul>

  <h2>「まだ売ると決めていない」段階でも大丈夫です</h2>
  <p>査定や相談に、売却の確約は必要ありません。価格を知ったうえでじっくり検討する——それも大切な選択です。しつこい営業は一切いたしませんので、情報収集の一歩としてお気軽にご利用ください。</p>

  <div class="center-actions">
    <a class="btn btn--primary" href="/satei/">無料査定を依頼する</a>
    <a class="btn btn--outline" href="/sell/flow/">売却の流れを見る</a>
  </div>
</div></section>
'''
})

# ====================================================================
# 4. 売却の流れ
# ====================================================================
STEPS = [
  ("無料査定・ご相談", "最短当日〜", "まずは机上査定で概算価格を把握。ご希望や状況をうかがい、訪問査定で精度の高い価格を算出します。この段階で費用はかかりません。"),
  ("媒介契約の締結", "1〜3日", "販売戦略・価格・売出し時期にご納得いただいたうえで媒介契約を締結。契約形態（専任・一般等）のメリット・デメリットも正直にご説明します。"),
  ("売却準備・販売開始", "1〜2週間", "写真撮影・VR撮影・ホームステージング・必要に応じてインスペクションを実施。ポータルサイト掲載や購入希望者への紹介で販売を開始します。"),
  ("内見対応・条件交渉", "1〜3ヶ月", "購入希望者の内見に対応し、価格・引渡し時期などの条件を交渉。売主の立場に立って、納得のいく着地点を一緒に探ります。"),
  ("売買契約の締結", "1日", "条件が整ったら売買契約を締結。重要事項説明は宅地建物取引士が責任を持って行い、手付金を受領します。"),
  ("決済・引渡し", "契約から1〜2ヶ月", "残代金の受領、登記手続き、鍵の引渡しを行い、売却が完了します。住み替えの場合は新居の購入とスケジュールを調整します。"),
]
def steps_html():
    out = []
    for title, period, body in STEPS:
        out.append(f'<li><span class="step-meta">目安：{period}</span><h3>{title}</h3><p style="margin:0;color:var(--color-ink-soft);">{body}</p></li>')
    return "\n".join(out)

PAGES.append({
  "path": "sell/flow/index.html",
  "title": "不動産売却の流れ（査定→媒介→販売→引渡し）",
  "desc": f"{A}での不動産売却の流れを6ステップで解説。無料査定から媒介契約、販売活動、売買契約、決済・引渡しまで、各段階の内容と所要期間の目安を可視化。初めての売却でも安心して進められます。",
  "crumbs": [("ホーム", "/"), ("売却をお考えの方へ", "/sell/"), ("売却の流れ", None)],
  "body": page_hero("SELLING FLOW", "売却の流れ", "査定から引渡しまで。全体像がわかれば、不安は小さくなります。") + f'''
<section class="section"><div class="container narrow">
  <p class="lead text-center" style="margin-bottom:2.5rem;">不動産売却は、おおむね <strong>査定から引渡しまで3〜6ヶ月</strong> が目安です（物件・時期により変動します）。各ステップで何が起こり、どのくらい時間がかかるのかを、あらかじめ把握しておきましょう。</p>
  <ol class="steps">
{steps_html()}
  </ol>
  <div class="callout" style="margin-top:2.5rem;">
    <strong>所要期間はあくまで目安です。</strong><br>{A}・{S}は需要の安定したエリアですが、価格設定や時期によって売却期間は変わります。「いつまでに売りたい」というご希望があれば、逆算したスケジュールをご提案します。期限が決まっている方には「買取保証」も有効です。
  </div>
  <div class="center-actions">
    <a class="btn btn--primary" href="/satei/">まずは無料査定から</a>
    <a class="btn btn--outline" href="/faq/">よくある質問を見る</a>
  </div>
</div></section>
'''
})

# ====================================================================
# 5. 売却事例・成約実績
# ====================================================================
CASES = [
  ("南烏山・中古マンション", ["マンション", f"{A}", "約2ヶ月で成約"], "売出 4,180万円 → 成約 4,080万円",
   "管理状態の良い築20年・3LDK。ホームステージングと専用VRで内見前の関心を高め、売出から2ヶ月で住み替えご家族にご成約。引渡し時期も買主と調整し、売主様の新居購入と両立できました。"),
  ("仙川・中古マンション", ["マンション", f"{S}", "約1.5ヶ月で成約"], "成約 5,250万円",
   "駅徒歩7分の人気立地。相場をふまえた適正価格でのスタートと、インスペクションによる安心材料の提示で、大きな値引きなく約1.5ヶ月のスピード成約となりました。"),
  ("千歳烏山・相続マンション", ["マンション", "相続", f"{A}", "約3ヶ月で成約"], "成約 3,680万円",
   "相続で取得されたお部屋。提携税理士と連携して相続登記・税金の段取りを整理し、売主様（ご兄弟）の意向をまとめながら販売。落ち着いて手続きを進め、円満にご売却いただけました。"),
]
def cases_html():
    out = []
    for title, tags, price, body in CASES:
        tag_html = "".join(f"<span>{t}</span>" for t in tags)
        out.append(f'''<article class="case">
  <div class="ph" style="min-height:170px;"><small>物件写真（差し替え予定）</small></div>
  <div class="case__body">
    <div class="case__tags">{tag_html}</div>
    <h3 style="margin:.2rem 0 .6rem;">{title}</h3>
    <p class="case__price">{price}</p>
    <p class="case__comment"><strong>担当より：</strong>{body}</p>
  </div>
</article>''')
    return "\n".join(out)

PAGES.append({
  "path": "sell/cases/index.html",
  "title": "売却事例・成約実績（千歳烏山・仙川）",
  "desc": f"{A}・{S}でのマンション売却の成約事例。いくらで・どのくらいの期間で売れたかを、担当コメント付きでご紹介します。{S}のマンション10件、{A}のマンション20件の取引実績。",
  "crumbs": [("ホーム", "/"), ("売却をお考えの方へ", "/sell/"), ("売却事例・成約実績", None)],
  "body": page_hero("CASE STUDIES", "売却事例・成約実績", "「いくらで・どのくらいで売れたか」で、信頼をお確かめください。") + f'''
<section class="section"><div class="container">
  <p class="lead text-center" style="margin-bottom:2.5rem;">これまでに、{S}のマンション10件・{A}のマンション20件をはじめ、多数の取引に携わってきました。代表的な成約事例を、担当コメントとともにご紹介します。</p>
  <div class="grid grid--3">
{cases_html()}
  </div>
  <p class="form__note text-center" style="margin-top:2rem;">※ 掲載事例は売主様の許可を得て、個人が特定されない範囲で内容を一部調整して掲載しています。金額・時期はイメージを含みます。</p>
  <div class="center-actions"><a class="btn btn--primary" href="/satei/">あなたの物件も査定する</a></div>
</div></section>
'''
})

# ====================================================================
# 6. 選ばれる理由
# ====================================================================
PAGES.append({
  "path": "reasons/index.html",
  "title": "デイズ不動産が選ばれる理由",
  "desc": f"VR内見・ホームステージング・インスペクション・買取保証・相続/住み替え対応——デイズ不動産の強みを、売主にとってのメリット（高く・早く・安心して売れる理由）として解説します。{A}・{S}の売却専門エージェント。",
  "crumbs": [("ホーム", "/"), ("選ばれる理由", None)],
  "body": page_hero("WHY US", "選ばれる理由", "サービスの数ではなく、「あなたの手取りと安心」で語ります。") + f'''
<section class="section"><div class="container">
  <p class="lead text-center" style="margin-bottom:2.5rem;">私たちの武器は、すべて「あなたが高く・早く・安心して売る」ための手段です。機能の名前ではなく、それがあなたにとって何の得になるのかでご説明します。</p>
  <div class="grid grid--2">
{strengths_cards()}
  </div>
</div></section>

<section class="section section--warm"><div class="container narrow prose">
  <h2>そして何より、「担当が変わらない」こと。</h2>
  <p>大手では、査定担当・販売担当・契約担当が分かれていたり、転勤で途中から担当が変わることも珍しくありません。デイズ不動産は、査定から引渡しまで代表の{BIZ['rep']}が一貫して担当します。あなたの事情を一番わかっている人間が、最後まで責任を持つ。これが、安心して任せていただける一番の理由だと考えています。</p>
  <div class="center-actions">
    <a class="btn btn--primary" href="/satei/">無料査定を依頼する</a>
    <a class="btn btn--outline" href="/agent/">担当者を見る</a>
  </div>
</div></section>
'''
})

# ====================================================================
# 7. エージェント紹介
# ====================================================================
PAGES.append({
  "path": "agent/index.html",
  "title": f"運営者紹介・エージェント紹介｜{BIZ['rep']}",
  "desc": f"デイズ不動産 代表 {BIZ['rep']}のプロフィール。大手仲介10年・延べ1,000件超の取引実績、宅地建物取引士・FP2級・相続診断士。{A}・{S}の不動産売却を一貫して担当します。",
  "crumbs": [("ホーム", "/"), ("運営者紹介", None)],
  "og_image": "/assets/img/agent.svg",
  "body": page_hero("YOUR AGENT", "運営者紹介", "顔の見える不動産屋でありたい。だから、すべて公開しています。") + f'''
<section class="section"><div class="container">
  <div class="profile">
    <div class="profile__photo">
      <img src="/assets/img/agent.svg" alt="デイズ不動産 代表 {BIZ['rep']}（差し替え予定）" width="600" height="720">
      <p class="profile__caption">※ 顔写真は差し替え予定です。プロフィール写真をご用意のうえ差し替えてください。</p>
    </div>
    <div>
      <p style="color:var(--color-accent);font-weight:700;margin:0;">デイズ不動産 代表</p>
      <h2 style="margin:.2rem 0 1rem;font-size:1.9rem;">{BIZ['rep']} <span style="font-size:1rem;color:var(--color-ink-soft);">（だて ゆうき）</span></h2>
      <ul class="cred-list">
        <li><span class="label">所属・提携</span><span>{BIZ['company']}</span></li>
        <li><span class="label">保有資格</span><span>宅地建物取引士／ファイナンシャル・プランナー2級／相続診断士</span></li>
        <li><span class="label">経歴</span><span>大手仲介会社にて10年勤務。延べ1,000件以上の取引に関与。</span></li>
        <li><span class="label">取引実績</span><span>{S}のマンション10件／{A}のマンション20件 ほか</span></li>
        <li><span class="label">専門エリア</span><span>{A}・{S}（京王線）</span></li>
      </ul>
    </div>
  </div>
</div></section>

<section class="section section--warm"><div class="container narrow prose">
  <h2>「会社の看板」ではなく、「私個人」で向き合うために。</h2>
  <p>大手仲介会社で10年、延べ1,000件以上のお取引に携わってきました。そこで学んだことは数えきれません。一方で、組織の事情で担当が変わったり、一人ひとりのお客様に十分な時間を割けない場面があったのも事実です。</p>
  <p>「{A}のことなら、この人に任せたい」——そう言っていただける、顔の見えるエージェントでありたい。その思いで、{BIZ['company']}と提携し、デイズ不動産として独立しました。査定から引渡しまで、すべて私が責任を持って担当します。</p>

  <h2>得意なこと</h2>
  <ul>
    <li><strong>住み替えの段取り設計</strong>：売りと買いを一体で考え、二重ローンや仮住まいのリスクを抑えます。</li>
    <li><strong>相続不動産のご相談</strong>：相続診断士として、税理士・司法書士と連携しながら、登記・分割・税金の論点を整理します。</li>
    <li><strong>資金計画のアドバイス</strong>：FP2級として、住宅ローンや売却後の資金計画まで踏み込んでご相談に乗ります。</li>
  </ul>

  <div class="callout"><strong>人柄・生活実感について：</strong>普段の暮らしや{A}での過ごし方など、人となりが伝わるエピソードは後日追記予定です。<!-- 指示書：人柄・生活実感は後日提供 → ここに追記してください --></div>

  <div class="center-actions">
    <a class="btn btn--primary" href="/satei/">この人に査定を頼む</a>
    <a class="btn btn--outline" href="/contact/">まずは相談する</a>
  </div>
</div></section>
'''
})

# ====================================================================
# 8. 会社概要
# ====================================================================
PAGES.append({
  "path": "company/index.html",
  "title": "会社概要",
  "desc": f"デイズ不動産の会社概要。屋号・代表者・提携先・宅地建物取引業免許番号・所在地・連絡先を掲載しています。{A}・{S}（京王線）の不動産売却専門。",
  "crumbs": [("ホーム", "/"), ("会社概要", None)],
  "body": page_hero("COMPANY", "会社概要") + f'''
<section class="section"><div class="container narrow">
  <div class="table-wrap">
  <table class="data">
    <tr><th>屋号</th><td>{BIZ['name']}</td></tr>
    <tr><th>代表者</th><td>{BIZ['rep']}（宅地建物取引士）</td></tr>
    <tr><th>所属・提携</th><td>{BIZ['company']}</td></tr>
    <tr><th>宅地建物取引業免許番号</th><td>{BIZ['license']}</td></tr>
    <tr><th>所在地</th><td>{BIZ['address']}</td></tr>
    <tr><th>電話番号</th><td><a href="tel:{BIZ['tel'].replace('-','')}">{BIZ['tel']}</a></td></tr>
    <tr><th>メール</th><td><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></td></tr>
    <tr><th>事業内容</th><td>不動産売買の仲介（売却・購入）／不動産に関する各種ご相談</td></tr>
    <tr><th>対応エリア</th><td>{A}を中心とした京王線沿線（{A}・{S}）</td></tr>
    <tr><th>保有資格</th><td>宅地建物取引士／ファイナンシャル・プランナー2級／相続診断士</td></tr>
  </table>
  </div>
  <div class="center-actions">
    <a class="btn btn--primary" href="/satei/">無料査定を依頼する</a>
    <a class="btn btn--outline" href="/agent/">代表のプロフィール</a>
  </div>
</div></section>
'''
})

# ====================================================================
# 9. お客様の声
# ====================================================================
PAGES.append({
  "path": "voice/index.html",
  "title": "お客様の声",
  "desc": f"{A}・{S}でデイズ不動産にご依頼いただいたお客様の声。売却のきっかけから結果まで、第三者の評価をご紹介します。",
  "crumbs": [("ホーム", "/"), ("お客様の声", None)],
  "body": page_hero("TESTIMONIALS", "お客様の声") + f'''
<section class="section"><div class="container">
  <div class="callout" style="max-width:760px;margin:0 auto 2.5rem;"><strong>準備中：</strong>お客様の声は現在収集中です。以下は掲載イメージ（サンプル）です。実際にいただいたお声に差し替えてください。可能な範囲でお名前・写真もご掲載いただくと、信頼性がさらに高まります。<!-- 指示書：お客様の声はこれから集める --></div>
  <div class="grid grid--3">
    <div class="voice-card">
      <p>住み替えで売却と購入を同時に進める必要があり不安でしたが、スケジュールを一緒に組み立ててくれて、二重ローンにならずに済みました。終始一人の担当者で安心でした。</p>
      <div class="voice-card__meta"><span class="ph" style="width:44px;height:44px;border-radius:50%;min-height:auto;"></span><span>{A} / 40代 ご夫婦<br>マンション売却・住み替え</span></div>
    </div>
    <div class="voice-card">
      <p>相続した実家の処分で何から手をつければいいか分からない状態でした。税理士さんも紹介してくれて、兄弟間の話もまとめてもらい、円満に売却できました。</p>
      <div class="voice-card__meta"><span class="ph" style="width:44px;height:44px;border-radius:50%;min-height:auto;"></span><span>{S} / 50代 男性<br>相続マンション売却</span></div>
    </div>
    <div class="voice-card">
      <p>VR内見やホームステージングのおかげか、思っていたより早く買主が見つかりました。値引きもほとんどなく、納得の価格で売れて感謝しています。</p>
      <div class="voice-card__meta"><span class="ph" style="width:44px;height:44px;border-radius:50%;min-height:auto;"></span><span>{A} / 30代 女性<br>マンション売却</span></div>
    </div>
  </div>
  <p class="form__note text-center" style="margin-top:1.5rem;">※ 上記は掲載イメージ（サンプル）です。</p>
</div></section>
'''
})

# ====================================================================
# 10. エリア紹介トップ
# ====================================================================
PAGES.append({
  "path": "area/index.html",
  "title": f"{A}の不動産・エリア紹介",
  "desc": f"{A}（世田谷区）を中心とした京王線エリアの不動産情報。{A}・{S}の街の特徴、対応範囲、相場感、専門性の根拠をまとめています。{A}の売却・査定はデイズ不動産へ。",
  "crumbs": [("ホーム", "/"), ("エリア情報", None)],
  "body": page_hero("AREA", f"{A}のエリア紹介", f"私たちの看板は、{A}という町です。") + f'''
<section class="section"><div class="container narrow prose">
  <p class="lead">デイズ不動産は、{A}を中心とした京王線エリア（{A}・{S}）に特化しています。広く浅くではなく、狭く深く。だからこそ、町の空気感や建物ごとの違いまで踏まえたご提案ができます。</p>

  <h2>{A}という町</h2>
  <p>{A}は、京王線で新宿から特急・急行も停まる利便性の高い駅でありながら、駅前には活気ある商店街が広がり、生活のしやすさと下町的な親しみやすさを併せ持つ町です。ファミリー層から単身者まで幅広い層に支持され、住宅需要が安定しているのが特徴です。再開発や駅前の変化の動きもあり、中長期的な資産性の面でも注目されています。</p>

  <h2>対応エリア</h2>
  <div class="ph" style="min-height:240px;margin:1rem 0;"><small>エリアマップ（差し替え予定）</small></div>
  <ul>
    <li><strong>{A}（世田谷区南烏山・北烏山ほか）</strong>：当社の中心エリア。マンションを中心に多数の取引実績があります。</li>
    <li><strong>{S}（調布市・京王線）</strong>：{A}に隣接する人気エリア。当社所在地でもあり、地域事情に精通しています。</li>
  </ul>

  <h2>「{A}専門」だからできること</h2>
  <ul>
    <li>建物ごとの管理状況や住み心地の違いを踏まえた、精度の高い査定。</li>
    <li>学区・周辺環境・駅前の変化といった、大手の画一的な資料には載らない一次情報の提供。</li>
    <li>このエリアで実際に売れた価格・期間に基づく、現実的な販売戦略。</li>
  </ul>

  <div class="grid grid--2" style="margin-top:2rem;">
    <a class="card" href="/area/info/" style="display:block;"><h3 style="margin-top:0;">地域情報（学区・環境・相場）</h3><p style="margin:0;color:var(--color-ink-soft);">学区の評判、周辺環境、相場動向など、暮らしと資産価値の一次情報。</p></a>
    <a class="card" href="/area/mansion/" style="display:block;"><h3 style="margin-top:0;">マンションデータ</h3><p style="margin:0;color:var(--color-ink-soft);">建物ごとの管理状況・相場・特徴を率直に解説（雛形ページ）。</p></a>
  </div>
</div></section>
'''
})

# ====================================================================
# 11. 地域情報（学区・環境・相場）
# ====================================================================
PAGES.append({
  "path": "area/info/index.html",
  "title": f"{A}の地域情報（学区・周辺環境・相場動向）",
  "desc": f"{A}の学区評判、周辺環境、駅前の変化、マンション相場の動向など、地元エージェントによる一次情報。{A}での売却判断に役立つリアルな地域情報をまとめています。",
  "crumbs": [("ホーム", "/"), ("エリア情報", "/area/"), ("地域情報", None)],
  "body": page_hero("LOCAL INFO", f"{A}の地域情報", "大手が書けない、地元のリアル。") + f'''
<section class="section"><div class="container narrow prose">
  <div class="callout"><strong>このページについて：</strong>以下は地域情報の構成例です。実際の数値・評判は最新の一次情報に基づき随時更新してください。一次情報の蓄積が、そのまま専門性の証明になります。</div>

  <h2>学区の評判</h2>
  <p>{A}周辺は、ファミリー層に人気の住宅地として、教育環境への関心が高いエリアです。通学区域となる小・中学校の評判や通学路の安全性は、ファミリー向け物件の売却において価格に影響する重要な要素です。お住まいの住所がどの学区に該当するか、その学区がどう評価されているかは、査定時に具体的にお伝えします。</p>

  <h2>周辺環境・暮らしやすさ</h2>
  <ul>
    <li><strong>商業</strong>：駅前商店街、スーパー、各種チェーン店がそろい、日常の買い物に困りません。</li>
    <li><strong>交通</strong>：京王線で新宿まで好アクセス。特急・急行停車駅としての利便性。</li>
    <li><strong>子育て・医療</strong>：公園、保育施設、クリニックなど生活インフラが充実。</li>
  </ul>

  <h2>駅前・再開発の動き</h2>
  <p>{A}駅周辺では、街の利便性や景観に関わる変化の動きがあります。こうした動向は中長期の資産価値に影響するため、売り時の判断材料としてご説明します。</p>

  <h2>相場動向</h2>
  <div class="table-wrap">
  <table class="data">
    <thead><tr><th>種別 / エリア</th><th>相場の目安（例）</th><th>傾向</th></tr></thead>
    <tbody>
      <tr><td>中古マンション / {A}</td><td>（最新の成約事例に基づき記載）</td><td>需要安定</td></tr>
      <tr><td>中古マンション / {S}</td><td>（最新の成約事例に基づき記載）</td><td>需要安定</td></tr>
    </tbody>
  </table>
  </div>
  <p class="form__note">※ 上記は表の雛形です。実際の相場は最新の成約データに基づき更新してください。個別の物件価格は無料査定で具体的にお出しします。</p>

  <div class="center-actions"><a class="btn btn--primary" href="/satei/">自分の物件の相場を調べる</a></div>
</div></section>
'''
})

# ====================================================================
# 12. マンション個別ページ（雛形）
# ====================================================================
PAGES.append({
  "path": "area/mansion/index.html",
  "title": f"マンション個別ページ（雛形）｜{A}のマンションデータ",
  "desc": f"{A}・{S}のマンションを建物ごとに解説する個別ページの雛形。管理状況・相場・特徴・率直な利点と注意点をまとめ、資産価値の判断材料を提供します。",
  "crumbs": [("ホーム", "/"), ("エリア情報", "/area/"), ("マンションデータ", None)],
  "body": page_hero("MANSION DATA", "マンション個別ページ（雛形）", "建物ごとの「本当のところ」を、率直に。") + f'''
<section class="section"><div class="container narrow prose">
  <div class="callout"><strong>これは雛形（テンプレート）ページです。</strong>建物ごとに複製し、実在のマンション名・データに置き換えてご利用ください。建物単位のページを増やすことが、サイトの資産の核になります。</div>

  <div class="ph" style="min-height:260px;margin:1.5rem 0;"><small>建物外観写真（差し替え予定）</small></div>

  <h2>○○マンション（建物名）の概要</h2>
  <div class="table-wrap">
  <table class="data">
    <tr><th>所在地</th><td>世田谷区南烏山○丁目（例）</td></tr>
    <tr><th>最寄り駅</th><td>京王線「{A}」駅 徒歩○分</td></tr>
    <tr><th>築年・構造</th><td>築○年／RC造○階建（例）</td></tr>
    <tr><th>総戸数</th><td>○戸（例）</td></tr>
    <tr><th>間取り</th><td>1LDK〜3LDK（例）</td></tr>
    <tr><th>管理形態</th><td>全部委託／日勤（例）</td></tr>
  </table>
  </div>

  <h2>管理状況</h2>
  <p>マンションの資産価値は「管理を買え」と言われるほど、管理状況に左右されます。修繕積立金の積立状況、大規模修繕の実施履歴と今後の計画、管理組合の運営状況などを率直に評価して記載します。<!-- 実データに置き換え --></p>

  <h2>相場・売買動向</h2>
  <p>この建物で過去にどのくらいの価格・期間で成約しているか、現在の売出状況はどうかを記載します。<!-- 実データに置き換え --></p>

  <h2>率直な、利点と注意点</h2>
  <div class="grid grid--2">
    <div class="callout" style="margin:0;"><strong>◎ 利点</strong><br>立地・管理・間取りなど、この建物ならではの強みを具体的に。</div>
    <div class="callout" style="margin:0;border-left-color:#b03b2e;"><strong>△ 注意点</strong><br>築年数・設備・コスト面など、買主が気にする点も正直に。隠さないことが信頼につながります。</div>
  </div>

  <div class="center-actions"><a class="btn btn--primary" href="/satei/">この建物の部屋を査定する</a></div>
</div></section>
'''
})

# ====================================================================
# 13. コラム一覧
# ====================================================================
POSTS = [
  ("/column/chitosekarasuyama-soba/", "2026-05-20", ["相場", A], f"{A}のマンション相場は今どうなっている？地元エージェントの見方", f"直近の成約事例から、{A}のマンション相場の現在地と、売り時の考え方を解説します。"),
  ("/column/", "2026-05-10", ["売却ノウハウ"], "中古マンションを高く売るための「内見前」チェックリスト（準備中）", "内見の第一印象で価格は変わります。売主ができる準備をまとめます。"),
  ("/column/", "2026-04-28", ["相続"], f"相続した{A}の家、売る前に確認したい3つのこと（準備中）", "相続不動産の売却でつまずきやすいポイントを、相続診断士が整理します。"),
]
def posts_html():
    out = []
    for url, date, tags, title, excerpt in POSTS:
        tag_html = "".join(f'<span class="tag">{t}</span>' for t in tags)
        out.append(f'''<li><a href="{url}">
      <div class="ph" style="min-height:140px;"><small>記事サムネイル</small></div>
      <div class="post-body">
        <time datetime="{date}">{date.replace('-','.')}</time> {tag_html}
        <h3>{title}</h3>
        <p style="margin:0;font-size:.9rem;color:var(--color-ink-soft);">{excerpt}</p>
      </div>
    </a></li>''')
    return "\n".join(out)

PAGES.append({
  "path": "column/index.html",
  "title": f"コラム・ブログ｜{A}の不動産売却の知識",
  "desc": f"{A}・{S}の不動産売却に役立つコラム。相場動向、売却ノウハウ、相続、地域情報など、地元エージェントによる一次情報を発信します。",
  "crumbs": [("ホーム", "/"), ("コラム・ブログ", None)],
  "body": page_hero("COLUMN", "コラム・ブログ", f"{A}の不動産にまつわる、役に立つ話を少しずつ。") + f'''
<section class="section"><div class="container narrow">
  <ul class="post-list">
{posts_html()}
  </ul>
  <p class="form__note text-center" style="margin-top:1.5rem;">※「準備中」の記事は今後公開予定です。地域ネタやQ&Aを継続的に追加していきます。</p>
</div></section>
'''
})

# ====================================================================
# 14. コラム記事（雛形）
# ====================================================================
PAGES.append({
  "path": "column/chitosekarasuyama-soba/index.html",
  "title": f"{A}のマンション相場は今どうなっている？地元エージェントの見方",
  "desc": f"{A}のマンション相場の現在地を、直近の成約事例をもとに地元エージェントが解説。売り時の考え方、価格を左右する要因、{A}ならではの注意点まで。",
  "crumbs": [("ホーム", "/"), ("コラム・ブログ", "/column/"), (f"{A}のマンション相場は今どうなっている？", None)],
  "body": page_hero("COLUMN", f"{A}のマンション相場は今どうなっている？", "") + f'''
<section class="section"><div class="container narrow prose">
  <div class="article-meta">
    <time datetime="2026-05-20">2026.05.20</time>
    <span><span class="tag">相場</span> <span class="tag">{A}</span></span>
    <span>文：{BIZ['rep']}（宅地建物取引士）</span>
  </div>

  <div class="callout"><strong>記事雛形：</strong>このページはコラム記事のテンプレートです。見出し構成を参考に、最新データと一次情報で本文を更新してください。</div>

  <p class="lead">「{A}のマンション、今売ったらいくらになる？」——最近よくいただくご質問です。この記事では、直近の成約事例をもとに、{A}のマンション相場の現在地と、売り時の考え方を地元エージェントの目線で解説します。</p>

  <h2>結論：{A}は需要が安定したエリア</h2>
  <p>{A}は京王線の特急・急行停車駅で、新宿へのアクセスと商店街の生活利便性を兼ね備えた人気エリアです。そのため住宅需要は底堅く、適正な価格設定をすれば過度に売れ残るリスクは比較的小さいエリアと言えます。<!-- 最新の市況に合わせて更新 --></p>

  <h2>価格を左右する3つの要因</h2>
  <ol>
    <li><strong>立地（駅距離・周辺環境）</strong>：駅徒歩、商店街や学校との距離。</li>
    <li><strong>建物の管理状況</strong>：修繕積立金・大規模修繕・管理組合の運営。</li>
    <li><strong>専有部分の状態</strong>：間取り・階数・向き・リフォーム履歴。</li>
  </ol>

  <h2>{A}で売るときの注意点</h2>
  <p>需要が安定している一方で、相場より強気すぎる価格でスタートすると、結局値下げして「出し直し」になり、かえって安く・遅く売れてしまうことがあります。最初の価格設定が何より重要です。</p>

  <h2>まとめ</h2>
  <p>{A}のマンションは、適正価格と的確な見せ方がそろえば、十分に良い条件で売却が狙えるエリアです。具体的な金額は物件ごとに大きく異なりますので、まずは無料査定で現在の価格レンジをご確認ください。</p>

  <div class="center-actions"><a class="btn btn--primary" href="/satei/">無料査定で相場を確認する</a></div>
</div></section>
'''
})

# ====================================================================
# 15. 購入をお考えの方へ
# ====================================================================
PAGES.append({
  "path": "buy/index.html",
  "title": f"{A}で購入をお考えの方へ",
  "desc": f"{A}・{S}でマイホームの購入をお考えの方へ。購入の流れ、資金計画、地元エージェントだからできる物件選びのサポートをご紹介します。",
  "crumbs": [("ホーム", "/"), ("購入をお考えの方へ", None)],
  "body": page_hero("FOR BUYERS", "購入をお考えの方へ", f"{A}で「いい買い物」をするために。") + f'''
<section class="section"><div class="container narrow prose">
  <p class="lead">デイズ不動産は売却を主軸としていますが、{A}・{S}での購入のご相談も承っています。売却の現場を知るエージェントだからこそ、「買ったあとに後悔しない物件選び」をお手伝いできます。</p>

  <h2>地元エージェントに購入を相談するメリット</h2>
  <ul>
    <li><strong>建物ごとの実情がわかる</strong>：管理状況や住み心地など、資料に出ない情報をお伝えします。</li>
    <li><strong>適正価格の見極め</strong>：売却の相場観があるからこそ、「高値づかみ」を避けられます。</li>
    <li><strong>資金計画まで相談できる</strong>：FP2級として、住宅ローンや諸費用も含めた計画をご提案します。</li>
  </ul>

  <h2>購入の流れ（概略）</h2>
  <ol>
    <li>ご希望・予算のヒアリング</li>
    <li>資金計画・ローン事前審査</li>
    <li>物件のご紹介・内見</li>
    <li>購入申込み・条件交渉</li>
    <li>売買契約・住宅ローン本審査</li>
    <li>決済・引渡し</li>
  </ol>

  <div class="callout">※ 当ページは今後、取扱物件の増加に合わせて拡充予定です。購入のご相談はお問い合わせよりお気軽にどうぞ。</div>

  <div class="center-actions"><a class="btn btn--primary" href="/contact/">購入について相談する</a></div>
</div></section>
'''
})

# ====================================================================
# 16. お問い合わせ
# ====================================================================
CONTACT_FORM = f'''
<form class="form" data-validate novalidate>
  <!-- 送信先（フォームサービス等）を後で設定 -->
  <div class="form-success" role="status">お問い合わせありがとうございます。内容を確認し、{BIZ['rep']}より追ってご連絡いたします。（これはデモ表示です／実際の送信先は未設定です）</div>

  <div class="form__row">
    <label for="c-type">お問い合わせ種別 <span class="req">必須</span></label>
    <select id="c-type" name="type" required>
      <option value="">選択してください</option>
      <option>売却の相談</option><option>購入の相談</option><option>相続の相談</option><option>その他</option>
    </select>
    <p class="error-msg">種別を選択してください。</p>
  </div>
  <div class="form__row">
    <label for="c-name">お名前 <span class="req">必須</span></label>
    <input type="text" id="c-name" name="name" required>
    <p class="error-msg">お名前をご入力ください。</p>
  </div>
  <div class="form__row">
    <label for="c-email">メールアドレス <span class="req">必須</span></label>
    <input type="email" id="c-email" name="email" required>
    <p class="error-msg">正しいメールアドレスをご入力ください。</p>
  </div>
  <div class="form__row">
    <label for="c-tel">電話番号 <span class="opt">任意</span></label>
    <input type="tel" id="c-tel" name="tel">
  </div>
  <div class="form__row">
    <label for="c-msg">お問い合わせ内容 <span class="req">必須</span></label>
    <textarea id="c-msg" name="msg" rows="5" required></textarea>
    <p class="error-msg">お問い合わせ内容をご入力ください。</p>
  </div>
  <div class="form__row">
    <label class="form__note" style="display:flex;gap:.6rem;align-items:flex-start;font-weight:400;color:var(--color-ink);">
      <input type="checkbox" name="agree" required style="width:auto;margin-top:.4rem;">
      <span><a href="/privacy/" target="_blank" rel="noopener">プライバシーポリシー</a>に同意のうえ送信します <span class="req">必須</span></span>
    </label>
    <p class="error-msg">プライバシーポリシーへの同意が必要です。</p>
  </div>
  <button type="submit" class="btn btn--primary btn--lg btn--block">この内容で送信する</button>
</form>
'''
PAGES.append({
  "path": "contact/index.html",
  "title": "お問い合わせ",
  "desc": f"デイズ不動産へのお問い合わせ。売却・購入・相続など、不動産に関する一般的なご相談はこちらから。お電話（{BIZ['tel']}）・メールでも承ります。",
  "crumbs": [("ホーム", "/"), ("お問い合わせ", None)],
  "cta": False,
  "body": page_hero("CONTACT", "お問い合わせ", "査定以外のご相談・ご質問は、こちらからどうぞ。") + f'''
<section class="section"><div class="container narrow">
  <div class="grid grid--2" style="margin-bottom:2.5rem;">
    <div class="card"><h3 style="margin-top:0;">お電話でのお問い合わせ</h3><p style="margin:0 0 .5rem;">代表 {BIZ['rep']} 直通</p><p style="font-family:var(--font-serif);font-size:1.5rem;margin:0;"><a href="tel:{BIZ['tel'].replace('-','')}">{BIZ['tel']}</a></p><p style="margin:.5rem 0 0;font-size:.85rem;color:var(--color-ink-soft);">受付時間：10:00〜19:00（不定休）</p></div>
    <div class="card"><h3 style="margin-top:0;">メールでのお問い合わせ</h3><p style="margin:0;"><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></p><p style="margin:.8rem 0 0;font-size:.85rem;color:var(--color-ink-soft);">物件の査定をご希望の方は、<a href="/satei/">無料査定フォーム</a>が便利です。</p></div>
  </div>
  {CONTACT_FORM}
</div></section>
'''
})

# ====================================================================
# 17. FAQ（FAQPage 構造化データ）
# ====================================================================
FAQS = [
  ("査定や相談に費用はかかりますか？", "いいえ、査定・ご相談はすべて無料です。机上査定・訪問査定のいずれも費用はいただきません。売却が成立した場合にのみ、法令で定められた範囲の仲介手数料を申し受けます。"),
  ("まだ売ると決めていませんが、査定だけでも大丈夫ですか？", "もちろん大丈夫です。「いくらで売れるか知りたいだけ」という段階のご相談も歓迎しています。査定結果をもとにじっくりご検討ください。しつこい営業は一切いたしません。"),
  ("査定にはどのくらい時間がかかりますか？", "机上査定（簡易査定）であれば、最短で当日〜2営業日以内に概算価格をお出しします。現地を確認する訪問査定の場合は、日程調整のうえ、より精度の高い価格をご提示します。"),
  (f"なぜ{A}・{S}に特化しているのですか？", f"狭く深く地域を見続けることで、建物ごとの管理状況や学区・周辺環境といった一次情報に基づく、精度の高いご提案ができるからです。広域を浅く扱うより、{A}という町に集中するほうが、売主様の利益につながると考えています。"),
  ("売却にかかる費用にはどんなものがありますか？", "主なものに、仲介手数料、印紙税、抵当権抹消費用、住宅ローンの返済手数料、譲渡所得が出た場合の税金などがあります。売却前に、手取り額の目安を具体的にご説明しますのでご安心ください。"),
  ("住みながらでも売却できますか？", "はい、お住まいになりながらの売却が一般的です。内見の日程は売主様のご都合に合わせて調整します。VR内見を活用すれば、内見対応の負担を減らすこともできます。"),
  ("売れなかったらどうなりますか？", "万一の備えとして「買取保証」をご用意しています。一定期間内に売れない場合は当社グループが買い取るため、住み替えの期限が決まっている方でも安心して計画を立てられます。"),
  ("相続した不動産の売却も相談できますか？", "はい、相続診断士として、提携の税理士・司法書士と連携しながら対応します。相続登記や遺産分割、税金の論点を整理したうえで、売却を進めます。"),
]
def faq_jsonld():
    import json as _json
    return _json.dumps({
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in FAQS
        ],
    }, ensure_ascii=False, indent=2)
def faq_html():
    out = []
    for q, a in FAQS:
        out.append(f'<details class="faq-item"><summary>{q}</summary><div class="faq-a">{a}</div></details>')
    return "\n".join(out)

PAGES.append({
  "path": "faq/index.html",
  "title": "よくあるご質問（FAQ）",
  "desc": f"不動産売却に関するよくあるご質問。査定費用、売却期間、必要な費用、{A}に特化する理由、相続・住み替え、買取保証など、売主の疑問にお答えします。",
  "crumbs": [("ホーム", "/"), ("よくあるご質問", None)],
  "extra_jsonld": [faq_jsonld()],
  "body": page_hero("FAQ", "よくあるご質問", "売却の「気になる」を、先回りでお答えします。") + f'''
<section class="section"><div class="container narrow">
{faq_html()}
  <div class="callout" style="margin-top:2rem;">ここに載っていないご質問は、<a href="/contact/">お問い合わせ</a>または<a href="/satei/">無料査定フォーム</a>のご相談欄からお気軽にどうぞ。</div>
</div></section>
'''
})

# ====================================================================
# 18. プライバシーポリシー
# ====================================================================
PAGES.append({
  "path": "privacy/index.html",
  "title": "プライバシーポリシー",
  "desc": f"デイズ不動産のプライバシーポリシー。査定・お問い合わせで取得する個人情報の利用目的・管理方針・第三者提供・開示等の取り扱いについて定めています。",
  "crumbs": [("ホーム", "/"), ("プライバシーポリシー", None)],
  "cta": False,
  "body": page_hero("PRIVACY POLICY", "プライバシーポリシー") + f'''
<section class="section"><div class="container narrow prose">
  <p>{BIZ['name']}（以下「当社」といいます）は、お客様の個人情報の重要性を認識し、適切に取り扱うために、以下のとおりプライバシーポリシーを定めます。</p>

  <h2>1. 取得する個人情報</h2>
  <p>当社は、査定依頼・お問い合わせの際に、氏名、住所（物件所在地を含む）、電話番号、メールアドレス、ご相談内容等の個人情報を取得します。</p>

  <h2>2. 利用目的</h2>
  <ul>
    <li>不動産の査定・売却・購入に関するご相談への対応およびご連絡のため</li>
    <li>査定結果・物件情報・各種ご提案の提供のため</li>
    <li>契約の締結・履行および各種手続きのため</li>
    <li>サービス向上のための分析、およびご案内のため</li>
  </ul>

  <h2>3. 第三者提供</h2>
  <p>当社は、法令に基づく場合を除き、あらかじめご本人の同意を得ることなく個人情報を第三者に提供しません。ただし、売却・購入の手続きに必要な範囲で、提携先（{BIZ['company']}、提携する司法書士・税理士・金融機関等）に提供する場合があります。</p>

  <h2>4. 個人情報の管理</h2>
  <p>当社は、個人情報の漏えい・滅失・毀損を防止するため、適切な安全管理措置を講じ、個人情報を正確かつ最新の状態に保つよう努めます。</p>

  <h2>5. 開示・訂正・利用停止</h2>
  <p>ご本人から個人情報の開示・訂正・削除・利用停止のお申し出があった場合は、ご本人であることを確認のうえ、法令に従い速やかに対応します。</p>

  <h2>6. お問い合わせ窓口</h2>
  <p>個人情報の取り扱いに関するお問い合わせは、下記までご連絡ください。<br>
  {BIZ['name']}（代表：{BIZ['rep']}）<br>
  所在地：{BIZ['address']}<br>
  電話：{BIZ['tel']} ／ メール：{BIZ['email']}</p>

  <h2>7. 改定</h2>
  <p>本ポリシーの内容は、法令の変更等に応じて予告なく改定することがあります。最新の内容は本ページに掲載します。</p>

  <p class="form__note">制定日：2026年6月1日</p>
</div></section>
'''
})

# ====================================================================
# 19. 404 ページ
# ====================================================================
PAGES.append({
  "path": "404.html",
  "title": "ページが見つかりません（404）",
  "desc": "お探しのページは見つかりませんでした。",
  "crumbs": [("ホーム", "/"), ("404", None)],
  "cta": False,
  "body": f'''
<section class="section" style="text-align:center;"><div class="container narrow">
  <p style="font-family:var(--font-serif);font-size:5rem;color:var(--color-accent);margin:0;line-height:1;">404</p>
  <h1 style="margin:.5rem 0 1rem;">ページが見つかりませんでした</h1>
  <p class="lead">お探しのページは、移動または削除された可能性があります。お手数ですが、以下からお探しください。</p>
  <div class="center-actions">
    <a class="btn btn--primary" href="/">トップへ戻る</a>
    <a class="btn btn--outline" href="/satei/">無料査定</a>
    <a class="btn btn--outline" href="/sell/">売却について</a>
    <a class="btn btn--outline" href="/contact/">お問い合わせ</a>
  </div>
</div></section>
'''
})

# ====================================================================
# 補助ファイル：sitemap.xml / robots.txt
# ====================================================================
SITEMAP_URLS = [
  ("/", "1.0"), ("/satei/", "1.0"), ("/sell/", "0.9"), ("/sell/flow/", "0.8"),
  ("/sell/cases/", "0.7"), ("/reasons/", "0.8"), ("/agent/", "0.9"),
  ("/company/", "0.6"), ("/voice/", "0.6"), ("/area/", "0.8"),
  ("/area/info/", "0.7"), ("/area/mansion/", "0.6"), ("/column/", "0.6"),
  ("/column/chitosekarasuyama-soba/", "0.5"), ("/buy/", "0.6"),
  ("/contact/", "0.7"), ("/faq/", "0.7"), ("/privacy/", "0.3"),
]
def sitemap_xml():
    urls = "\n".join(
        f'  <url><loc>{BASE_URL}{path}</loc><lastmod>2026-06-01</lastmod><priority>{pr}</priority></url>'
        for path, pr in SITEMAP_URLS)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            f'{urls}\n</urlset>\n')

ROBOTS = f'''User-agent: *
Allow: /

Sitemap: {BASE_URL}/sitemap.xml
'''

EXTRA_FILES = {
    "sitemap.xml": sitemap_xml(),
    "robots.txt": ROBOTS,
}
