# -*- coding: utf-8 -*-
"""Static site builder for the Petro Baraka prototype (Phase 2).

Reads  : tools/src/home.ar.html  (master Arabic homepage, unmodified source), translations and data
Writes : /index.html, /<inner>.html, /fr/*.html, /en/*.html, /assets/js/i18n-<lang>.js

Run:  python tools/build.py
      python tools/build.py home      # only rebuild the three homepages + i18n data
      python tools/build.py inner     # only rebuild inner pages (needs homepages built before? no)
"""
import copy
import json
import posixpath
import re
import sys
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit

from bs4 import BeautifulSoup, Comment, NavigableString, Tag

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))

from i18n_home import TR  # noqa: E402
from data_i18n import LANGS, i18n_payload, PRODUCTS  # noqa: E402

SRC_HOME = TOOLS / 'src' / 'home.ar.html'
AR_RE = re.compile(r'[\u0600-\u06FF]')

SLUG = {
    'ar': {'home': 'index.html', 'about': 'about.html', 'products': 'products.html', 'quality': 'quality.html',
           'news': 'news.html', 'baraka-pro': 'baraka-pro.html', 'contact': 'contact.html'},
    'fr': {'home': 'index.html', 'about': 'a-propos.html', 'products': 'produits.html', 'quality': 'qualite.html',
           'news': 'actualites.html', 'baraka-pro': 'baraka-pro.html', 'contact': 'contact.html'},
    'en': {'home': 'index.html', 'about': 'about.html', 'products': 'products.html', 'quality': 'quality.html',
           'news': 'news.html', 'baraka-pro': 'baraka-pro.html', 'contact': 'contact.html'},
}
PAGE_KEYS = ['home', 'about', 'products', 'quality', 'news', 'baraka-pro', 'contact']

# Homepage anchors -> page that hosts them (single source of truth for link rebasing)
ANCHOR_PAGE = {
    'home': 'home', 'main': 'home', 'about': 'about', 'activities': 'about', 'capabilities': 'about',
    'products': 'products', 'catalog': 'products', 'zit-bladi': 'products',
    'quality': 'quality', 'certifications': 'quality', 'partners': 'about',
    'baraka-pro': 'baraka-pro', 'locator': 'baraka-pro', 'news': 'news',
    'contact': 'contact', 'contact-form': 'contact',
}

# Demo-action buttons/links that become real page links. Arabic label -> (page_key, fragment, query)
DEMO_LINK = {
    'صفحة عن الشركة': ('about', '', ''),
    'صفحة الأنشطة': ('about', 'activities', ''),
    'صفحة المنشآت الصناعية': ('about', 'capabilities', ''),
    'الكتالوج الكامل للمنتجات': ('products', 'products', ''),
    'ملفات TDS / SDS': ('contact', 'contact-form', 'subject=docs'),
    'صفحة الجودة': ('quality', '', ''),
    'الشهادات والاعتمادات': ('quality', 'certifications', ''),
    'صفحة الأخبار والفعاليات': ('news', '', ''),
    'خبر المعرض الدولي للصناعة والطاقة': ('news', 'article-expo', ''),
    'خبر إطلاق تركيبة جديدة': ('news', 'article-brake', ''),
    'خبر معايير Baraka Pro': ('news', 'article-pro', ''),
    'صفحة Baraka Pro Service': ('baraka-pro', '', ''),
    'أداة البحث عن ورشة': ('baraka-pro', 'locator', ''),
    'نموذج التواصل مع الفريق': ('contact', '', ''),
    'نموذج طلب شراكة': ('contact', '', 'subject=partnership'),
    'طلب شراكة توزيع': ('contact', '', 'subject=distribution'),
    'طلب عرض سعر للشركات': ('contact', '', 'subject=quote'),
    'أداة Zit Bladi لاختيار الزيت': ('products', 'zit-bladi', ''),
    'صفحة الوظائف': ('contact', '', 'subject=careers'),
}
KEEP_DEMO_ACTIONS = {'تحميل الكتالوج'}

# Activities card-hit labels ("اكتشف نشاط ...") all lead to the about page activities section.
ACTIVITY_PREFIX = 'اكتشف نشاط '


def page_path(lang, key):
    p = SLUG[lang][key]
    return p if lang == 'ar' else f'{lang}/{p}'


def rel(from_path, to_path):
    d = posixpath.dirname(from_path) or '.'
    return posixpath.relpath(to_path, d)


def page_url(to_lang, cur_path, key, frag='', query=''):
    r = rel(cur_path, page_path(to_lang, key))
    if query:
        r += '?' + query
    if frag:
        r += '#' + frag
    return r


def asset(cur_path, path):
    return rel(cur_path, path)


def page_key_from_path(lang, path):
    norm = posixpath.normpath(path)
    for k in PAGE_KEYS:
        if posixpath.normpath(page_path(lang, k)) == norm:
            return k
    return None


# ---------------------------------------------------------------------------
# Homepage localisation
# ---------------------------------------------------------------------------
MISSING = set()


def tr_string(val, lang, where):
    if lang == 'ar' or not AR_RE.search(val):
        return val
    idx = 0 if lang == 'fr' else 1
    if val in TR:
        return TR[val][idx]
    s = val.strip()
    if s in TR:
        lead = val[:len(val) - len(val.lstrip())]
        trail = val[len(val.rstrip()):]
        return lead + TR[s][idx] + trail
    n = re.sub(r'\s+', ' ', s)
    if n in TR:
        lead = val[:len(val) - len(val.lstrip())]
        trail = val[len(val.rstrip()):]
        return lead + TR[n][idx] + trail
    MISSING.add((where, s))
    return val


def localize_tree(soup, lang):
    if lang == 'ar':
        return
    for node in list(soup.find_all(string=True)):
        if isinstance(node, Comment):
            continue
        parent = node.parent
        if parent and parent.name in ('script', 'style'):
            continue
        new = tr_string(str(node), lang, 'text<' + (parent.name if parent else '?') + '>')
        if new != str(node):
            node.replace_with(new)
    attrs = ('alt', 'aria-label', 'title', 'content', 'placeholder', 'data-demo-action', 'value')
    for tag in soup.find_all(True):
        for a in attrs:
            if a in tag.attrs and isinstance(tag.attrs[a], str) and AR_RE.search(tag.attrs[a]):
                tag.attrs[a] = tr_string(tag.attrs[a], lang, f'@{tag.name}[{a}]')


def contains_arabic(s):
    return bool(s and AR_RE.search(s))


def convert_demo_buttons(soup, lang, cur_path, page_key='home'):
    """Turn demo-action buttons that now have real destinations into anchors."""
    for btn in list(soup.select('[data-demo-action]')):
        action = btn.get('data-demo-action', '').strip()
        target = DEMO_LINK.get(action)
        if not target and action.startswith(ACTIVITY_PREFIX):
            target = ('about', 'activities', '')
        if not target:
            continue
        page, frag, query = target
        if page_key == 'home' and page == 'products' and frag == 'zit-bladi':
            page, frag = 'home', 'zit-bladi'
        btn.name = 'a'
        btn.attrs.pop('type', None)
        btn.attrs.pop('data-demo-action', None)
        btn['href'] = page_url(lang, cur_path, page, frag, query)


def convert_lang_switchers(soup, lang, cur_path, page_key):
    for btn in list(soup.select('button.lang__btn[data-lang]')):
        l = btn.get('data-lang')
        a = soup.new_tag('a')
        a['class'] = list(btn.get('class', []))
        a['href'] = page_url(l, cur_path, page_key)
        a['hreflang'] = l
        a['lang'] = l
        a['data-lang'] = l
        if l == lang:
            a['aria-current'] = 'true'
        for extra in ('aria-label', 'title'):
            if extra in btn.attrs:
                a[extra] = btn.attrs[extra]
        a.string = btn.get_text()
        btn.replace_with(a)


def fix_asset_urls(soup, cur_path):
    """Rewrite root-relative asset references for pages inside language folders."""
    for tag, attr in (('link', 'href'), ('script', 'src'), ('img', 'src'), ('source', 'src'), ('source', 'srcset')):
        for el in soup.find_all(tag):
            v = el.get(attr)
            if isinstance(v, str) and v.startswith('assets/'):
                el[attr] = asset(cur_path, v)


def ensure_alternates(soup, lang, cur_path, key):
    head = soup.head
    for old in head.select('link[rel="alternate"][hreflang], link[rel="canonical"]'):
        old.decompose()
    anchor = head.find('link', rel='stylesheet')
    can = soup.new_tag('link')
    can['rel'] = 'canonical'
    can['href'] = rel(cur_path, page_path(lang, key))
    if anchor is not None:
        anchor.insert_before(can)
    else:
        head.append(can)
    for l in ['ar', 'fr', 'en', 'x-default']:
        ln = soup.new_tag('link')
        ln['rel'] = 'alternate'
        ln['hreflang'] = l
        ln['href'] = page_url('ar' if l == 'x-default' else l, cur_path, key)
        if anchor is not None:
            anchor.insert_before(ln)
        else:
            head.append(ln)


def add_scripts_and_styles(soup, lang, cur_path):
    head = soup.head
    # Phase-2 stylesheet after the main one
    link = soup.new_tag('link')
    link['rel'] = 'stylesheet'
    link['href'] = asset(cur_path, 'assets/css/pages.css')
    head.append(link)
    # config.js + i18n-<lang>.js before main.js, all deferred
    main_script = soup.find('script', src=re.compile(r'assets/js/main\.js'))
    if main_script is not None:
        main_script['src'] = asset(cur_path, 'assets/js/main.js')
        for src in ('assets/js/config.js', f'assets/js/i18n-{lang}.js'):
            s = soup.new_tag('script')
            s['src'] = asset(cur_path, src)
            s['defer'] = ''
            main_script.insert_before(s)
    html = soup.html
    html['lang'] = lang
    html['dir'] = 'rtl' if lang == 'ar' else 'ltr'
    html['data-lang'] = lang
    html['data-page'] = 'home'
    html['data-base'] = ''


def build_home_soup(lang):
    soup = BeautifulSoup(SRC_HOME.read_text(encoding='utf-8'), 'html.parser')
    cur_path = page_path(lang, 'home')
    # Conversions must happen BEFORE translation: they match Arabic source labels.
    convert_lang_switchers(soup, lang, cur_path, 'home')
    convert_demo_buttons(soup, lang, cur_path, 'home')
    localize_tree(soup, lang)
    # Nav CTA + mobile drawer CTA -> contact page partnership request
    cta = soup.select_one('.nav__cta')
    if cta is not None:
        cta['href'] = page_url(lang, cur_path, 'contact', '', 'subject=partnership')
    mc = soup.select_one('.mobile-menu__foot a.btn')
    if mc is not None:
        mc['href'] = page_url(lang, cur_path, 'contact', '', 'subject=partnership')
    fix_asset_urls(soup, cur_path)
    ensure_alternates(soup, lang, cur_path, 'home')
    add_scripts_and_styles(soup, lang, cur_path)
    return soup


def write_home(lang):
    soup = build_home_soup(lang)
    out = ROOT / page_path(lang, 'home')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(str(soup), encoding='utf-8')
    print('wrote', out.relative_to(ROOT))


def write_i18n(lang):
    payload = i18n_payload(lang)
    payload['pages'] = SLUG[lang]
    out = ROOT / 'assets' / 'js' / f'i18n-{lang}.js'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text('/* Generated by tools/build.py — edit tools/data_i18n.py instead. */\n'
                   'window.PB_I18N = ' + json.dumps(payload, ensure_ascii=False, indent=1) + ';\n', encoding='utf-8')
    print('wrote', out.relative_to(ROOT))


# ---------------------------------------------------------------------------
# Inner pages
# ---------------------------------------------------------------------------
NAV_TARGET = {
    'home': ('home', ''), 'about': ('about', ''), 'activities': ('about', 'activities'),
    'products': ('products', ''), 'quality': ('quality', ''), 'baraka-pro': ('baraka-pro', ''),
    'news': ('news', ''), 'contact': ('contact', ''),
}


def _append_html(parent, html, soup):
    frag = BeautifulSoup(html, 'html.parser')
    for node in list(frag.contents):
        if isinstance(node, Tag):
            parent.append(node.extract())
        elif isinstance(node, NavigableString) and str(node).strip():
            parent.append(NavigableString(str(node)))


def _copy_section(home, sec_id, new_id=None):
    sec = home.find('section', id=sec_id)
    if sec is None:
        raise RuntimeError('section not found: ' + sec_id)
    frag = BeautifulSoup(str(sec), 'html.parser')
    node = frag.find('section')
    if new_id:
        node['id'] = new_id
    return node


def rebase_content_links(root, lang, cur_path, page_key):
    """Rewrite links inside reused/new content so they work from an inner page."""
    for a in list(root.select('a[href]')):
        href = a['href']
        if href.startswith(('mailto:', 'tel:', 'http://', 'https://')):
            continue
        if 'data-demo-action' in a.attrs:
            continue
        path, sep, frag = href.partition('#')
        path_only = path.split('?')[0]
        cur_file = posixpath.basename(cur_path)
        if path_only in ('', cur_file):
            if not frag:
                a.decompose()  # self link without fragment: drop it
                continue
            target = ANCHOR_PAGE.get(frag)
            if target is None or target == page_key:
                a['href'] = '#' + frag
            else:
                a['href'] = page_url(lang, cur_path, target, '' if frag == target else frag)
        # other same-folder page links stay valid as-is


def rebase_shell(soup, lang, cur_path, page_key):
    cur_file = posixpath.basename(cur_path)
    nav_active = page_key
    for link in soup.select('.nav__link[data-nav]'):
        key = link.get('data-nav')
        page, frag = NAV_TARGET.get(key, (key, ''))
        link['href'] = page_url(lang, cur_path, page, frag)
        active = (key == nav_active)
        link['class'] = [c for c in link.get('class', []) if c != 'is-active'] + (['is-active'] if active else [])
        if active:
            link['aria-current'] = 'page'
        elif 'aria-current' in link.attrs:
            del link['aria-current']
    for link in soup.select('.brand'):
        link['href'] = rel(cur_path, page_path(lang, 'home'))
    for link in soup.select('.mobile-nav a[data-menu-link]'):
        href = link.get('href', '')
        key = href.lstrip('#')
        page, frag = NAV_TARGET.get(key, (key, ''))
        link['href'] = page_url(lang, cur_path, page, frag)
        link['class'] = [c for c in link.get('class', []) if c != 'is-active'] + (['is-active'] if key == nav_active else [])
        if key == nav_active:
            link['aria-current'] = 'page'
    for sel in ('.nav__cta', '.mobile-menu__foot a.btn', '.cta--mobile'):
        for link in soup.select(sel):
            link['href'] = page_url(lang, cur_path, 'contact', '', 'subject=partnership')
    # Footer columns
    for link in soup.select('.footer__col a[href]'):
        if link.get('data-tab-jump'):
            cat = link['data-tab-jump']
            if page_key == 'products':
                link['href'] = '#products'
            else:
                link['href'] = page_url(lang, cur_path, 'products', '', 'cat=' + cat)
            continue
        href = link['href']
        path, sep, frag = href.partition('#')
        path_only = path.split('?')[0]
        if path_only in ('', cur_file):
            if not frag:
                link.decompose()
                continue
            target = ANCHOR_PAGE.get(frag)
            if target is None or target == page_key:
                link['href'] = '#' + frag
            else:
                link['href'] = page_url(lang, cur_path, target, '' if frag == target else frag)
    # Footer note links that stayed demo actions need nothing; social buttons stay toasts.
    # Language switchers
    for a in soup.select('a.lang__btn[data-lang]'):
        l = a.get('data-lang')
        a['href'] = page_url(l, cur_path, page_key)
        if l == lang:
            a['aria-current'] = 'true'
        elif 'aria-current' in a.attrs:
            del a['aria-current']


def localize_inner_attrs(soup, lang):
    """Translate any remaining Arabic attributes in newly built content (none expected)."""
    if lang == 'ar':
        return
    for tag in soup.find_all(True):
        for a in ('alt', 'aria-label', 'title', 'placeholder'):
            if a in tag.attrs and isinstance(tag.attrs[a], str) and AR_RE.search(tag.attrs[a]):
                tag.attrs[a] = tr_string(tag.attrs[a], lang, f'inner@{tag.name}[{a}]')


def build_inner(lang, key):
    import content_pages as C
    home = build_home_soup(lang)
    cur_path = page_path(lang, key)
    cur_file = posixpath.basename(cur_path)
    soup = BeautifulSoup(str(home), 'html.parser')

    # --- head
    title, desc = C.PAGE_META[key][lang]
    soup.title.string = title
    md = soup.find('meta', attrs={'name': 'description'})
    if md is not None:
        md['content'] = desc
    ensure_alternates(soup, lang, cur_path, key)

    html = soup.html
    html['data-page'] = key

    rebase_shell(soup, lang, cur_path, key)

    main = soup.find('main', id='main')
    main.clear()

    if key == 'about':
        _append_html(main, C.hero_about(lang), soup)
        for sid in ('about', 'activities', 'capabilities', 'partners'):
            node = _copy_section(home, sid)
            rebase_content_links(node, lang, cur_path, key)
            main.append(node)
        _append_html(main, C.band_about(lang), soup)
    elif key == 'products':
        _append_html(main, C.hero_products(lang), soup)
        node = _copy_section(home, 'products')
        rebase_content_links(node, lang, cur_path, key)
        main.append(node)
        _append_html(main, '<div class="container docs-wrap">' + C.docs_strip(lang) + '</div>' + C.band_products(lang), soup)
    elif key == 'quality':
        _append_html(main, C.hero_quality(lang), soup)
        node = _copy_section(home, 'quality')
        rebase_content_links(node, lang, cur_path, key)
        main.append(node)
        _append_html(main, C.cert_section(lang) + C.band_quality(lang), soup)
    elif key == 'baraka-pro':
        _append_html(main, C.hero_pro(lang), soup)
        node = _copy_section(home, 'baraka-pro')
        rebase_content_links(node, lang, cur_path, key)
        main.append(node)
        _append_html(main, C.locator_section(lang) + C.band_pro(lang), soup)
    elif key == 'news':
        _append_html(main, C.hero_news(lang) + C.news_section(lang) + C.band_news(lang), soup)
    elif key == 'contact':
        _append_html(main, C.hero_contact(lang) + C.contact_page(lang), soup)
    else:
        raise RuntimeError('unknown page ' + key)

    fix_inner_content(main, lang, cur_path)
    localize_inner_attrs(soup, lang)
    return soup


def fix_inner_content(main, lang, cur_path):
    """Resolve slugs / image paths in content generated with canonical (AR) filenames."""
    slug_map = {SLUG['ar'][k]: SLUG[lang][k] for k in PAGE_KEYS if SLUG[lang][k] != SLUG['ar'][k]}
    for a in main.select('a[href]'):
        href = a['href']
        for src_slug, dst_slug in slug_map.items():
            if href == src_slug or href.startswith(src_slug + '?') or href.startswith(src_slug + '#'):
                a['href'] = dst_slug + href[len(src_slug):]
    for img in main.select('img[src]'):
        src = img['src']
        if not src.startswith(('assets/', '../', 'http://', 'https://', 'data:')):
            img['src'] = asset(cur_path, 'assets/images/' + src)


def write_inner(lang, key):
    soup = build_inner(lang, key)
    out = ROOT / page_path(lang, key)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(str(soup), encoding='utf-8')
    print('wrote', out.relative_to(ROOT))


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    for lg in LANGS:
        write_i18n(lg)
    if what in ('all', 'home'):
        for lg in LANGS:
            write_home(lg)
    if what in ('all', 'inner'):
        for lg in LANGS:
            for k in PAGE_KEYS:
                if k == 'home':
                    continue
                write_inner(lg, k)
    if MISSING:
        print('\n!! MISSING TRANSLATIONS:')
        for where, s in sorted(MISSING):
            print('  ', where, '|', s)
        sys.exit(2)
