#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
デイズ不動産 静的サイト ジェネレーター
------------------------------------------------------------------
このスクリプトは「純粋な静的HTML」を出力するための開発補助ツールです。
出力された .html / .xml / .txt はビルド不要でそのままサーバーに置けます。
ヘッダー・フッター・査定CTA・JSON-LD を一箇所で管理し、全ページの
整合性を保つために使います。文言の修正はこのファイルを編集して
  python3 _generator/build.py
で再生成してください（手書きHTMLを直接編集してもOK）。
"""
import json, os
from config import BIZ, BASE_URL

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ====================================================================
# 共通パーツ
# ====================================================================
NAV_ITEMS = [
    ("売却をお考えの方へ", "/sell/"),
    ("売却の流れ", "/sell/flow/"),
    ("選ばれる理由", "/reasons/"),
    ("エリア情報", "/area/"),
    ("運営者紹介", "/agent/"),
    ("よくある質問", "/faq/"),
]

def realestate_jsonld():
    data = {
        "@context": "https://schema.org",
        "@type": "RealEstateAgent",
        "name": BIZ["name"],
        "image": BASE_URL + "/assets/img/og-default.svg",
        "logo": BASE_URL + "/assets/img/logo.svg",
        "url": BASE_URL + "/",
        "telephone": BIZ["tel"],
        "email": BIZ["email"],
        "priceRange": "無料査定・仲介",
        "address": {
            "@type": "PostalAddress",
            "addressRegion": "東京都",
            "addressLocality": "調布市",
            "streetAddress": "仙川町",
            "addressCountry": "JP",
        },
        "areaServed": [
            {"@type": "Place", "name": "東京都世田谷区 千歳烏山"},
            {"@type": "Place", "name": "東京都調布市 仙川"},
        ],
        "knowsAbout": ["不動産売却", "不動産査定", "住み替え", "相続不動産", "マンション売却"],
        "founder": {
            "@type": "Person",
            "name": BIZ["rep"],
            "jobTitle": "代表 / 宅地建物取引士",
        },
        "parentOrganization": {"@type": "Organization", "name": BIZ["company"]},
        "hasCredential": ["宅地建物取引士", "ファイナンシャル・プランナー2級", "相続診断士"],
        "slogan": "千歳烏山の不動産売却なら、デイズ不動産。",
    }
    return json.dumps(data, ensure_ascii=False, indent=2)

def breadcrumb_jsonld(crumbs):
    items = []
    for i, (name, url) in enumerate(crumbs, start=1):
        item = {"@type": "ListItem", "position": i, "name": name}
        if url:
            item["item"] = BASE_URL + url
        items.append(item)
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": items,
    }, ensure_ascii=False, indent=2)

def breadcrumb_html(crumbs):
    lis = []
    for name, url in crumbs:
        if url:
            lis.append(f'<li><a href="{url}">{name}</a></li>')
        else:
            lis.append(f'<li aria-current="page">{name}</li>')
    return ('<nav class="breadcrumb" aria-label="パンくずリスト"><div class="container">'
            f'<ol>{"".join(lis)}</ol></div></nav>')

def header_html():
    nav = "".join(f'<li><a href="{url}">{name}</a></li>' for name, url in NAV_ITEMS)
    return f'''<header class="site-header">
  <div class="container site-header__inner">
    <a class="brand" href="/" aria-label="{BIZ['name']} トップ">
      <img src="/assets/img/logo.svg" alt="{BIZ['name']} ロゴ" width="40" height="40">
      <span class="brand__name">{BIZ['name']}<small>千歳烏山の不動産売却</small></span>
    </a>
    <nav class="nav" aria-label="グローバルナビ">
      <button class="nav-toggle" aria-label="メニューを開く" aria-expanded="false"><span></span><span></span><span></span></button>
      <ul class="nav__list">{nav}</ul>
      <a class="header-cta" href="/satei/">無料査定<span class="cta-full">はこちら</span></a>
    </nav>
  </div>
</header>'''

def cta_block(variant="default"):
    """本文末尾の査定CTAブロック（全ページ共通）"""
    return f'''<section class="cta-block" aria-label="無料査定のご案内">
  <div class="container">
    <p class="lead-en" style="color:#a9854f;letter-spacing:.2em;font-family:var(--font-serif);font-size:.8rem;margin-bottom:.8rem;">FREE ASSESSMENT</p>
    <h2>{BIZ['area_main']}の売却、まずは無料査定から。</h2>
    <p>「いくらで売れる？」を、{BIZ['area_main']}に精通した宅地建物取引士がお調べします。机上査定なら入力1分・最短当日回答。しつこい営業は一切いたしません。</p>
    <div class="cta-block__actions">
      <a class="btn btn--primary btn--lg" href="/satei/">無料査定を依頼する</a>
      <a class="btn btn--ghost-light btn--lg" href="/contact/">まずは相談する</a>
    </div>
    <p class="cta-block__tel">お電話でも受付：<a href="tel:{BIZ['tel'].replace('-','')}">{BIZ['tel']}</a>（{BIZ['rep']} 直通）</p>
  </div>
</section>'''

def footer_html():
    return f'''<footer class="site-footer">
  <div class="container site-footer__inner">
    <div class="site-footer__brand">
      <a class="brand" href="/" style="margin-bottom:1rem;">
        <img src="/assets/img/logo.svg" alt="{BIZ['name']} ロゴ" width="40" height="40">
        <span class="brand__name" style="color:#fff;">{BIZ['name']}</span>
      </a>
      <p style="font-size:.85rem;line-height:1.9;">{BIZ['area_main']}・{BIZ['area_sub']}（京王線）に特化した、売却専門の不動産エージェント。大手仲介で培った経験で、あなたの大切な資産の売却を伴走します。</p>
      <a class="btn btn--primary" href="/satei/" style="margin-top:1rem;">無料査定を依頼する</a>
    </div>
    <div>
      <h4>売却について</h4>
      <ul>
        <li><a href="/sell/">売却をお考えの方へ</a></li>
        <li><a href="/satei/">無料査定依頼</a></li>
        <li><a href="/sell/flow/">売却の流れ</a></li>
        <li><a href="/sell/cases/">売却事例・成約実績</a></li>
        <li><a href="/reasons/">選ばれる理由</a></li>
        <li><a href="/buy/">購入をお考えの方へ</a></li>
      </ul>
    </div>
    <div>
      <h4>エリア・会社情報</h4>
      <ul>
        <li><a href="/area/">{BIZ['area_main']}エリア紹介</a></li>
        <li><a href="/area/info/">地域情報（学区・相場）</a></li>
        <li><a href="/area/mansion/">マンションデータ</a></li>
        <li><a href="/column/">コラム・ブログ</a></li>
        <li><a href="/agent/">運営者紹介</a></li>
        <li><a href="/voice/">お客様の声</a></li>
        <li><a href="/faq/">よくあるご質問</a></li>
        <li><a href="/contact/">お問い合わせ</a></li>
        <li><a href="/privacy/">プライバシーポリシー</a></li>
      </ul>
    </div>
  </div>
  <div class="legal">
    <div class="container">
      <strong>{BIZ['name']}</strong>（提携：{BIZ['company']}）／ 代表：{BIZ['rep']}（宅地建物取引士）<br>
      宅地建物取引業免許番号：<strong>{BIZ['license']}</strong> ／ 所在地：{BIZ['address']}<br>
      TEL：{BIZ['tel']} ／ Email：{BIZ['email']}
    </div>
  </div>
  <div class="copyright">&copy; <span id="js-year">2026</span> {BIZ['name']} All rights reserved.</div>
</footer>'''

# ====================================================================
# ベーステンプレート
# ====================================================================
def render_page(path, title, desc, crumbs, body, extra_jsonld=None, og_image="/assets/img/og-default.svg", cta=True):
    """1ページ分の完全なHTML文字列を返す"""
    canonical = BASE_URL + "/" + (path[:-len("index.html")] if path.endswith("index.html") else path)
    canonical = canonical.rstrip("index.html") if path == "index.html" else canonical
    if path == "index.html":
        canonical = BASE_URL + "/"
    full_title = f"{title}｜{BIZ['name']}（{BIZ['area_main']}の不動産売却）"

    jsonld_blocks = [realestate_jsonld()]
    if crumbs and len(crumbs) > 1:
        jsonld_blocks.append(breadcrumb_jsonld(crumbs))
    if extra_jsonld:
        jsonld_blocks.extend(extra_jsonld)
    jsonld_html = "\n".join(
        f'<script type="application/ld+json">\n{b}\n</script>' for b in jsonld_blocks
    )

    bc_html = breadcrumb_html(crumbs) if crumbs and len(crumbs) > 1 else ""

    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="index, follow">
<meta name="theme-color" content="#1f3a5f">
<!-- OGP -->
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BIZ['name']}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE_URL}{og_image}">
<meta property="og:locale" content="ja_JP">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{full_title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE_URL}{og_image}">
<!-- Favicon -->
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/favicon.svg">
<!-- Fonts -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&family=Noto+Serif+JP:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css">
{jsonld_html}
</head>
<body>
{header_html()}
{bc_html}
<main id="main">
{body}
{cta_block() if cta else ""}
</main>
{footer_html()}
<script src="/js/main.js" defer></script>
</body>
</html>'''

def write(path, html):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)
    print("  wrote", path)

# ====================================================================
# 各ページの本文
# ====================================================================
from pages import PAGES, EXTRA_FILES  # noqa: E402

def main():
    print("Generating pages...")
    for p in PAGES:
        html = render_page(
            path=p["path"], title=p["title"], desc=p["desc"],
            crumbs=p.get("crumbs"), body=p["body"],
            extra_jsonld=p.get("extra_jsonld"),
            og_image=p.get("og_image", "/assets/img/og-default.svg"),
            cta=p.get("cta", True),
        )
        write(p["path"], html)
    for path, content in EXTRA_FILES.items():
        write(path, content)
    print("Done. %d pages + %d extra files." % (len(PAGES), len(EXTRA_FILES)))

if __name__ == "__main__":
    main()
