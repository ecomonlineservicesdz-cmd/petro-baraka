# -*- coding: utf-8 -*-
"""Inner-page content for the Petro Baraka prototype (AR / FR / EN).

Every helper returns an HTML string. Demo data is always labelled as such.
Sections reused from the homepage (about, activities, capabilities, products,
quality, partners, pro) are injected by tools/build.py; this module only
provides the page hero, new sections (docs, certifications, news list,
workshop locator, contact) and the closing red band.
"""
from data_i18n import WILAYAS, SERVICES, LANGS

IDX = {'ar': 0, 'fr': 1, 'en': 2}


def pick(lang, ar, fr, en):
    return (ar, fr, en)[IDX[lang]]


ARROW = '<svg class="ico ico--arrow" aria-hidden="true"><use href="#ico-arrow"/></svg>'


def btn(href, label, cls='btn btn--red'):
    return f'<a class="{cls}" href="{href}"><span>{label}</span>{ARROW}</a>'


def link_arrow(href, label, extra=''):
    return f'<a class="link-arrow{extra}" href="{href}"><span>{label}</span>{ARROW}</a>'


def meta(num, en, ar):
    return (
        '<div class="sec-meta">'
        f'<span class="sec-meta__num mono" dir="ltr">{num}</span>'
        f'<span class="sec-meta__label" dir="ltr">{en}</span>'
        '<span class="sec-meta__line" aria-hidden="true"></span>'
        f'<span class="sec-meta__ar">{ar}</span>'
        '</div>'
    )


def sec_head(meta_html, title_html, title_id, lead_html=None):
    aside = ''
    if lead_html:
        aside = f'<div class="sec-head__aside"><p class="sec-lead">{lead_html}</p></div>'
    return (
        '<header class="sec-head" data-reveal>'
        f'{meta_html}'
        f'<div class="sec-head__row"><h2 class="sec-title" id="{title_id}">{title_html}</h2>{aside}</div>'
        '</header>'
    )


def page_hero(lang, crumb_current, index, title, lead, actions=None, home_href='index.html'):
    ri = pick(lang,
              '<nav class="crumbs" aria-label="مسار التنقل"><a href="' + home_href + '">الرئيسية</a><span class="crumbs__sep" aria-hidden="true">/</span><span aria-current="page">' + crumb_current + '</span></nav>',
              '<nav class="crumbs" aria-label="Fil d’Ariane"><a href="' + home_href + '">Accueil</a><span class="crumbs__sep" aria-hidden="true">/</span><span aria-current="page">' + crumb_current + '</span></nav>',
              '<nav class="crumbs" aria-label="Breadcrumb"><a href="' + home_href + '">Home</a><span class="crumbs__sep" aria-hidden="true">/</span><span aria-current="page">' + crumb_current + '</span></nav>')
    acts = ''
    if actions:
        acts = '<div class="page-hero__actions">' + ''.join(btn(h, l, c) for h, l, c in actions) + '</div>'
    return (
        f'<section class="page-hero" aria-labelledby="page-title">'
        f'<div class="container page-hero__inner">'
        f'{ri}'
        f'<span class="page-hero__index" aria-hidden="true">{index}</span>'
        f'<h1 class="page-hero__title" id="page-title">{title}</h1>'
        f'<p class="page-hero__lead">{lead}</p>'
        f'{acts}'
        f'</div></section>'
    )


def band(lang, kicker, title, text, actions):
    acts = ''.join(btn(h, l, c) for h, l, c in actions)
    return (
        '<section class="band" aria-label="' + pick(lang, 'الدعوة إلى الإجراء', 'Appel à l’action', 'Call to action') + '">'
        '<div class="container band__inner">'
        '<div class="band__copy">'
        f'<span class="band__kicker">{kicker}</span>'
        f'<h2>{title}</h2>'
        f'<p>{text}</p>'
        '</div>'
        f'<div class="band__actions">{acts}</div>'
        '</div></section>'
    )


# ---------------------------------------------------------------------------
# Shared page metadata (title / meta description) and heroes
# ---------------------------------------------------------------------------
PAGE_META = {
    'about': {
        'ar': ('عن الشركة — Petro Baraka', 'تعرّف على Petro Baraka: قصة المؤسسة، أنشطتها، قدراتها الصناعية وشركائها — صفحة توضيحية.'),
        'fr': ('À propos — Petro Baraka', 'Découvrez Petro Baraka : histoire, activités, capacités industrielles et partenaires — page de démonstration.'),
        'en': ('About — Petro Baraka', 'Discover Petro Baraka: company story, activities, industrial capabilities and partners — demo page.'),
    },
    'products': {
        'ar': ('المنتجات — Petro Baraka', 'كتالوج توضيحي لزيوت المحركات، الزيوت الصناعية، الشحوم وسوائل السيارات مع أداة Zit Bladi.'),
        'fr': ('Produits — Petro Baraka', 'Catalogue de démonstration : huiles moteur, huiles industrielles, graisses et liquides automobiles, avec l’outil Zit Bladi.'),
        'en': ('Products — Petro Baraka', 'Demo catalogue of engine oils, industrial oils, greases and automotive fluids, with the Zit Bladi finder.'),
    },
    'quality': {
        'ar': ('الجودة — Petro Baraka', 'منهج الجودة في Petro Baraka: فحص المواد الأولية، مراقبة العمليات، اختبار المنتج النهائي ومساحات الشهادات الرسمية.'),
        'fr': ('Qualité — Petro Baraka', 'La démarche qualité de Petro Baraka : contrôle des matières, maîtrise des opérations, tests du produit fini et espaces réservés aux certifications officielles.'),
        'en': ('Quality — Petro Baraka', 'Petro Baraka’s quality approach: raw material inspection, process control, finished product testing and placeholders for official certifications.'),
    },
    'baraka-pro': {
        'ar': ('Baraka Pro Service — Petro Baraka', 'خدمات صيانة السيارات من Baraka Pro: تغيير الزيت، الفلاتر، التشخيص والصيانة الدورية، مع محدد ورش توضيحي.'),
        'fr': ('Baraka Pro Service — Petro Baraka', 'Services automobiles Baraka Pro : vidange, filtres, diagnostic et entretien périodique, avec un localisateur d’ateliers de démonstration.'),
        'en': ('Baraka Pro Service — Petro Baraka', 'Baraka Pro automotive services: oil change, filters, diagnostics and scheduled maintenance, with a demo workshop locator.'),
    },
    'news': {
        'ar': ('الأخبار والفعاليات — Petro Baraka', 'أخبار Petro Baraka التوضيحية: مشاركة المعارض، إطلاق المنتجات ومبادرات Baraka Pro.'),
        'fr': ('Actualités et événements — Petro Baraka', 'Actualités de démonstration Petro Baraka : salons, lancements de produits et initiatives Baraka Pro.'),
        'en': ('News & events — Petro Baraka', 'Petro Baraka demo news: exhibitions, product launches and Baraka Pro initiatives.'),
    },
    'contact': {
        'ar': ('اتصل بنا — Petro Baraka', 'تواصل مع فريق Petro Baraka عبر النموذج التوضيحي الجاهز للربط بخدمة إرسال حقيقية.'),
        'fr': ('Contact — Petro Baraka', 'Contactez l’équipe Petro Baraka via le formulaire de démonstration, prêt à être relié à un service d’envoi réel.'),
        'en': ('Contact — Petro Baraka', 'Reach the Petro Baraka team through the demo form, ready to connect to a real submission service.'),
    },
}


def hero_about(lang):
    return page_hero(
        lang,
        pick(lang, 'عن الشركة', 'À propos', 'About'),
        '01',
        pick(lang,
             'أكثر من نشاط، <em>رؤية واحدة.</em>',
             'Plus qu’une activité, <em>une seule vision.</em>',
             'More than a business, <em>one vision.</em>'),
        pick(lang,
             'Petro Baraka مؤسسة جزائرية تجمع تصنيع الزيوت والشحوم، توزيع المنتجات البترولية ومنتجات وخدمات السيارات في منظومة واحدة. تعرّف على قصتنا، أنشطتنا، قدراتنا الصناعية وشركائنا.',
             'Petro Baraka est une entreprise algérienne qui réunit la fabrication d’huiles et de graisses, la distribution de produits pétroliers et les produits et services automobiles dans un seul écosystème. Découvrez notre histoire, nos activités, nos capacités industrielles et nos partenaires.',
             'Petro Baraka is an Algerian company uniting oil and grease manufacturing, petroleum product distribution and automotive products and services in one ecosystem. Discover our story, activities, industrial capabilities and partners.'),
        [
            ('#activities', pick(lang, 'استكشف أنشطتنا', 'Découvrir nos activités', 'Explore our activities'), 'btn btn--red btn--lg'),
            ('contact.html?subject=general#contact-form', pick(lang, 'تواصل مع فريقنا', 'Contacter notre équipe', 'Contact our team'), 'btn btn--ghost btn--lg'),
        ],
    )


def hero_products(lang):
    return page_hero(
        lang,
        pick(lang, 'المنتجات', 'Produits', 'Products'),
        '02',
        pick(lang,
             'زيوت ومنتجات <em>لكل مهمة.</em>',
             'Des huiles et des produits <em>pour chaque mission.</em>',
             'Oils and products <em>for every task.</em>'),
        pick(lang,
             'محفظة تجمع زيوت المحركات، الزيوت الصناعية والثقيلة، الشحوم وسوائل السيارات — مع مواصفات واضحة تساعدك على الاختيار. جميع العروض أدناه توضيحية وتُستبدل بالكتالوج الرسمي.',
             'Un portefeuille réunissant huiles moteur, huiles industrielles et lourdes, graisses et liquides automobiles — avec des spécifications claires pour vous aider à choisir. Toutes les présentations ci-dessous sont illustratives et seront remplacées par le catalogue officiel.',
             'A portfolio spanning engine oils, industrial and heavy-duty oils, greases and automotive fluids — with clear specifications to help you choose. All listings below are illustrative and will be replaced by the official catalogue.'),
        [
            ('#zit-bladi', pick(lang, 'جرّب Zit Bladi', 'Essayer Zit Bladi', 'Try Zit Bladi'), 'btn btn--red btn--lg'),
            ('contact.html?subject=quote#contact-form', pick(lang, 'اطلب عرض سعر', 'Demander un devis', 'Request a quote'), 'btn btn--ghost btn--lg'),
        ],
    )


def hero_quality(lang):
    return page_hero(
        lang,
        pick(lang, 'الجودة', 'Qualité', 'Quality'),
        '03',
        pick(lang,
             'الجودة ليست وعداً. إنها <em>منهج عمل.</em>',
             'La qualité n’est pas une promesse. C’est <em>une méthode de travail.</em>',
             'Quality is not a promise. It is <em>a way of working.</em>'),
        pick(lang,
             'كل منتج يحمل اسم Petro Baraka يجب أن يستحق الثقة الموضوعة فيه؛ لذلك نبني الجودة على الفحص، التوثيق، والتحسين المستمر. تستعرض هذه الصفحة المنهج التوضيحي، وتُترك مساحات الشهادات الرسمية فارغة إلى حين تسلّم وثائقها.',
             'Chaque produit portant le nom Petro Baraka doit mériter la confiance qu’on lui accorde ; c’est pourquoi nous fondons la qualité sur le contrôle, la documentation et l’amélioration continue. Cette page présente la démarche de démonstration et laisse les espaces de certifications officielles vides jusqu’à réception de leurs documents.',
             'Every product bearing the Petro Baraka name must deserve the trust placed in it; that is why we build quality on inspection, documentation and continuous improvement. This page presents the demo approach and leaves official certification spaces empty until their documents are supplied.'),
        [
            ('#quality', pick(lang, 'التزامنا بالجودة', 'Notre engagement qualité', 'Our quality commitment'), 'btn btn--red btn--lg'),
            ('#certifications', pick(lang, 'الشهادات والاعتمادات', 'Certifications et accréditations', 'Certifications & accreditations'), 'btn btn--ghost btn--lg'),
        ],
    )


def hero_pro(lang):
    return page_hero(
        lang,
        pick(lang, 'Baraka Pro', 'Baraka Pro', 'Baraka Pro'),
        '04',
        pick(lang,
             'ما بعد الزيت، <em>تجربة صيانة تستحق الثقة.</em>',
             'Au-delà de l’huile, <em>une expérience d’entretien digne de confiance.</em>',
             'Beyond oil, <em>a maintenance experience worth trusting.</em>'),
        pick(lang,
             'علامة فرعية متخصصة في خدمات السيارات، تستفيد من خبرة Petro Baraka في الزيوت والسوائل لتقديم تجربة عناية أوضح وأقرب إلى العميل. استعرض الخدمات ثم ابحث عن ورشة توضيحية قريبة منك.',
             'Une marque dédiée aux services automobiles, qui s’appuie sur l’expertise de Petro Baraka en huiles et liquides pour offrir une expérience d’entretien plus claire et plus proche du client. Découvrez les services puis trouvez un atelier de démonstration près de chez vous.',
             'A specialist automotive-service brand drawing on Petro Baraka’s expertise in oils and fluids to deliver a clearer, more customer-close care experience. Browse the services, then find a demo workshop near you.'),
        [
            ('#locator', pick(lang, 'ابحث عن ورشة', 'Trouver un atelier', 'Find a workshop'), 'btn btn--red btn--lg'),
            ('contact.html?subject=baraka-pro#contact-form', pick(lang, 'اطلب موعداً', 'Demander un rendez-vous', 'Request an appointment'), 'btn btn--ghost btn--lg'),
        ],
    )


def hero_news(lang):
    return page_hero(
        lang,
        pick(lang, 'الأخبار', 'Actualités', 'News'),
        '05',
        pick(lang,
             'آخر الأخبار <em>والفعاليات.</em>',
             'Les dernières actualités <em>et événements.</em>',
             'Latest news <em>and events.</em>'),
        pick(lang,
             'مواكبة لإطلاقات المنتجات، الشراكات، المعارض والمبادرات المؤسسية لـ Petro Baraka. جميع المقالات المعروضة توضيحية لأغراض التصميم ولا تعبّر عن إعلانات رسمية.',
             'Le suivi des lancements de produits, partenariats, salons et initiatives institutionnelles de Petro Baraka. Tous les articles présentés sont illustratifs, à but de conception, et ne constituent pas des annonces officielles.',
             'Covering Petro Baraka’s product launches, partnerships, trade shows and corporate initiatives. All articles shown are illustrative, for design purposes, and are not official announcements.'),
        [
            ('#article-expo', pick(lang, 'اقرأ الخبر الرئيسي', 'Lire l’article principal', 'Read the featured article'), 'btn btn--red btn--lg'),
        ],
    )


def hero_contact(lang):
    return page_hero(
        lang,
        pick(lang, 'اتصل بنا', 'Contact', 'Contact'),
        '06',
        pick(lang,
             'لنبدأ <em>الحديث.</em>',
             'Entamons <em>la discussion.</em>',
             'Let’s start <em>the conversation.</em>'),
        pick(lang,
             'سواء كنت تبحث عن مورد موثوق، أو فرصة توزيع، أو شريك لبناء علامة قوية في السوق الجزائرية — فريق Petro Baraka جاهز للاستماع إليك. املأ النموذج أدناه وسنعود إليك في أقرب وقت.',
             'Que vous cherchiez un fournisseur fiable, une opportunité de distribution ou un partenaire pour bâtir une marque forte sur le marché algérien — l’équipe Petro Baraka est prête à vous écouter. Remplissez le formulaire ci-dessous et nous reviendrons vers vous rapidement.',
             'Whether you need a reliable supplier, a distribution opportunity or a partner to build a strong brand in the Algerian market — the Petro Baraka team is ready to listen. Fill in the form below and we will get back to you shortly.'),
        [
            ('#contact-form', pick(lang, 'انتقل إلى النموذج', 'Aller au formulaire', 'Go to the form'), 'btn btn--red btn--lg'),
        ],
    )


# ---------------------------------------------------------------------------
# Products page — docs strip
# ---------------------------------------------------------------------------
def docs_strip(lang):
    return (
        '<div class="docs" data-reveal>'
        '<div class="docs__main">'
        f'<span class="docs__ico" aria-hidden="true"><svg class="ico"><use href="#ico-doc"/></svg></span>'
        '<div class="docs__text">'
        '<span class="mono">TECHNICAL DOCUMENTATION</span>'
        f'<h3>{pick(lang, "الكتالوج والوثائق الفنية (TDS / SDS)", "Catalogue et documentation technique (TDS / SDS)", "Catalogue & technical documentation (TDS / SDS)")}</h3>'
        f'<p>{pick(lang, "ملفات المنتجات الرسمية — الكتالوج العام، بطاقات البيانات التقنية وبطاقات السلامة — ستُتاح للتحميل بعد اعتمادها. يمكنك الآن طلب الوثائق المتعلقة بمنتج محدد عبر نموذج التواصل.", "Les documents officiels — catalogue général, fiches de données techniques et fiches de sécurité — seront téléchargeables après validation. Vous pouvez dès maintenant demander la documentation d’un produit précis via le formulaire de contact.", "Official documents — general catalogue, technical data sheets and safety data sheets — will be available for download once approved. You can already request documentation for a specific product through the contact form.")}</p>'
        '</div></div>'
        + btn('contact.html?subject=docs#contact-form', pick(lang, 'اطلب الوثائق الفنية', 'Demander la documentation', 'Request documentation'), 'btn btn--red')
        + '</div>'
    )


def band_about(lang):
    return band(lang, 'NEXT STEP',
                pick(lang, 'جاهز لاكتشاف منتجاتنا؟', 'Prêt à découvrir nos produits ?', 'Ready to explore our products?'),
                pick(lang, 'استعرض الكتالوج التوضيحي أو تواصل مع الفريق لطلب عرض سعر.', 'Parcourez le catalogue de démonstration ou contactez l’équipe pour demander un devis.', 'Browse the demo catalogue or contact the team to request a quote.'),
                [('products.html', pick(lang, 'استعرض المنتجات', 'Voir les produits', 'Browse products'), 'btn btn--dark'),
                 ('contact.html?subject=quote#contact-form', pick(lang, 'اطلب عرض سعر', 'Demander un devis', 'Request a quote'), 'btn btn--outline')])


def band_products(lang):
    return band(lang, 'NEXT STEP',
                pick(lang, 'هل لديكم منتج أو مواصفة محددة؟', 'Un produit ou une spécification précise ?', 'Have a specific product or specification in mind?'),
                pick(lang, 'أرسل لنا تفاصيل المنتج أو الكمية المطلوبة عبر نموذج التواصل، وسنعود إليك بعرض سعر توضيحي.', 'Envoyez-nous les détails du produit ou la quantité souhaitée via le formulaire de contact et nous reviendrons vers vous avec un devis de démonstration.', 'Send us the product details or quantity you need via the contact form and we will get back to you with a demo quote.'),
                [('contact.html?subject=quote#contact-form', pick(lang, 'اطلب عرض سعر', 'Demander un devis', 'Request a quote'), 'btn btn--dark'),
                 ('contact.html?subject=docs#contact-form', pick(lang, 'اطلب الوثائق الفنية', 'Demander la documentation', 'Request documentation'), 'btn btn--outline')])


# ---------------------------------------------------------------------------
# Quality page — certifications placeholders
# ---------------------------------------------------------------------------
SEAL_SVG = ('<svg class="cert-card__seal" viewBox="0 0 64 64" aria-hidden="true">'
            '<circle cx="32" cy="32" r="27" fill="none" stroke="currentColor" stroke-width="1.6" stroke-dasharray="4 4"/>'
            '<circle cx="32" cy="32" r="19" fill="none" stroke="currentColor" stroke-width="2"/>'
            '<path d="M24 32.5l5.4 5.4L41 26.5" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
            '</svg>')

CERT_CARDS = [
    ('CERT — 01',
     ('إدارة الجودة', 'Management de la qualité', 'Quality management'),
     ('شهادة نظام إدارة الجودة', 'Certification du système de management de la qualité', 'Quality management system certification'),
     ('مساحة مخصّصة لشهادة نظام إدارة الجودة عند اعتمادها رسمياً؛ تُدرج هنا صورة الوثيقة والجهة المانحة ونطاق التطبيق.',
      'Emplacement réservé à la certification du système de management de la qualité une fois officiellement obtenue ; l’image du document, l’organisme émetteur et le périmètre y seront insérés.',
      'Placeholder for the quality management system certificate once officially granted; the document image, issuing body and scope will be inserted here.')),
    ('CERT — 02',
     ('البيئة والسلامة', 'Environnement et sécurité', 'Environment & safety'),
     ('شهادة البيئة والصحة والسلامة المهنية', 'Certification environnement, santé et sécurité au travail', 'Environment, health & safety certification'),
     ('مساحة مخصّصة لشهادات البيئة والصحة والسلامة المهنية إن اعتمدت؛ لا تُعرض أي شهادة قبل التحقق من وثيقتها الرسمية.',
      'Emplacement réservé aux certifications environnement, santé et sécurité au travail si elles sont obtenues ; aucune certification n’est affichée avant vérification de son document officiel.',
      'Placeholder for environment, health & safety certifications if obtained; no certification is displayed before its official document is verified.')),
    ('CERT — 03',
     ('المختبر والفحوصات', 'Laboratoire et essais', 'Laboratory & testing'),
     ('اعتماد مختبر الفحوصات', 'Accréditation du laboratoire d’essais', 'Testing laboratory accreditation'),
     ('مساحة لاعتماد مختبر الفحوصات لدى جهة معترف بها، مع ذكر نطاق الفحوصات المعتمدة عند توفّرها.',
      'Emplacement pour l’accréditation du laboratoire d’essais auprès d’un organisme reconnu, avec le périmètre des essais accrédités lorsqu’il sera disponible.',
      'Placeholder for testing laboratory accreditation by a recognised body, with the accredited testing scope once available.')),
]


def cert_section(lang):
    cards = ''
    for index, tag, title, text in CERT_CARDS:
        cards += (
            '<article class="cert-card cut-tl" data-reveal>'
            f'<span class="cert-card__index mono" dir="ltr">{index}</span>'
            f'{SEAL_SVG}'
            f'<span class="cert-card__tag">{pick(lang, *tag)}</span>'
            f'<h3>{pick(lang, *title)}</h3>'
            f'<p>{pick(lang, *text)}</p>'
            f'<small>{pick(lang, "بانتظار الوثائق الرسمية", "En attente des documents officiels", "Awaiting official documents")}</small>'
            '</article>'
        )
    return (
        '<section class="section cert" id="certifications" aria-labelledby="cert-title">'
        '<div class="container">'
        + sec_head(
            meta('QC', 'CERTIFICATIONS & ACCREDITATIONS', pick(lang, 'الشهادات والاعتمادات', 'Certifications et accréditations', 'Certifications & accreditations')),
            pick(lang,
                 'شهادات واعتمادات <em>قيد الاستكمال.</em>',
                 'Des certifications <em>en cours de complétion.</em>',
                 'Certifications <em>still to be completed.</em>'),
            'cert-title',
            pick(lang,
                 'لن تُعرض أي شهادة أو علامة اعتماد قبل الحصول على وثائقها الرسمية من الجهات المانحة. البطاقات الثلاث أدناه مساحات محجوزة فقط توضّح شكل القسم النهائي.',
                 'Aucune certification ni marque d’accréditation ne sera affichée avant réception de ses documents officiels auprès des organismes émetteurs. Les trois cartes ci-dessous sont uniquement des emplacements réservés montrant l’aspect final de la section.',
                 'No certification or accreditation mark will be displayed before its official documents are obtained from the issuing bodies. The three cards below are placeholders only, showing how the final section will look.'),
        )
        + f'<div class="cert__grid">{cards}</div>'
        + f'<p class="cert-note" data-reveal><strong>{pick(lang, "ملاحظة:", "Remarque :", "Note:")}</strong> '
        + pick(lang,
               'تُستبدل البطاقات أعلاه بالشهادات الرسمية (صورة الوثيقة، الجهة المانحة، تاريخ السريان، النطاق) بعد تسلّمها من الجهة المختصة. كما أن لوحة مراقبة الجودة في الأعلى نموذج تصميمي وليست قراءة حقيقية.',
               'Les cartes ci-dessus seront remplacées par les certifications officielles (image du document, organisme émetteur, date de validité, périmètre) après réception des éléments auprès du service compétent. De même, le panneau de contrôle qualité ci-dessus est une maquette de conception et non une lecture réelle.',
               'The cards above will be replaced by the official certificates (document image, issuing body, validity date, scope) once received from the relevant department. Likewise, the quality-control panel above is a design mock-up, not a real reading.')
        + '</p>'
        '</div></section>'
    )


def band_quality(lang):
    return band(lang, 'NEXT STEP',
                pick(lang, 'هل تحتاجون إلى وثائق تقنية لمنتج؟', 'Besoin de documentation technique pour un produit ?', 'Need technical documentation for a product?'),
                pick(lang, 'اطلبوا بطاقات البيانات التقنية والسلامة أو الكتالوج العام عبر نموذج التواصل.', 'Demandez les fiches techniques et de sécurité ou le catalogue général via le formulaire de contact.', 'Request technical and safety data sheets or the general catalogue through the contact form.'),
                [('contact.html?subject=docs#contact-form', pick(lang, 'اطلب الوثائق الفنية', 'Demander la documentation', 'Request documentation'), 'btn btn--dark'),
                 ('products.html', pick(lang, 'استعرض المنتجات', 'Voir les produits', 'Browse products'), 'btn btn--outline')])


# ---------------------------------------------------------------------------
# News page — 4 demo articles
# ---------------------------------------------------------------------------
ARTICLES = [
    {
        'id': 'article-expo', 'img': 'meeting.jpg', 'w': 1229, 'h': 860, 'date': '18 DEC 2026 · 3 MIN READ',
        'cat': ('فعاليات', 'Événements', 'Events'),
        'alt': {
            'ar': 'صورة توضيحية لاجتماع عمل مؤسسي',
            'fr': 'Image d’illustration : réunion d’affaires institutionnelle',
            'en': 'Illustrative image of a corporate business meeting',
        },
        'title': {
            'ar': 'Petro Baraka تشارك في المعرض الدولي للصناعة والطاقة',
            'fr': 'Petro Baraka participe au Salon international de l’industrie et de l’énergie',
            'en': 'Petro Baraka at the International Industry & Energy Expo',
        },
        'p': [
            {'ar': 'تستعرض الشركة محفظتها من الزيوت الصناعية والحلول الموجهة لقطاع الطاقة خلال فعاليات المعرض، ضمن مساحة تجمع بين المنتج والحلول الفنية.',
             'fr': 'L’entreprise présente son portefeuille d’huiles industrielles et ses solutions dédiées au secteur de l’énergie à l’occasion du salon, sur un espace alliant produit et solutions techniques.',
             'en': 'The company showcases its industrial oils portfolio and energy-sector solutions at the exhibition, in a space combining products and technical solutions.'},
            {'ar': 'خلال أيام المعرض التوضيحي، يستقبل فريق Petro Baraka زوّار المنصة للتعرف على محفظة الزيوت الصناعية، ومناقشة احتياجات الصيانة في القطاع الطاقوي، واستكشاف فرص الشراكة مع الموزعين.',
             'fr': 'Pendant les journées de ce salon fictif, l’équipe Petro Baraka accueille les visiteurs pour présenter le portefeuille d’huiles industrielles, échanger sur les besoins de maintenance du secteur énergétique et explorer les opportunités de partenariat avec les distributeurs.',
             'en': 'During the days of this fictional exhibition, the Petro Baraka team welcomes visitors to discover the industrial oils portfolio, discuss maintenance needs in the energy sector and explore partnership opportunities with distributors.'},
        ],
    },
    {
        'id': 'article-brake', 'img': 'product-brake.jpg', 'w': 1145, 'h': 1374, 'date': '02 DEC 2026 · 2 MIN READ',
        'cat': ('منتجات', 'Produits', 'Products'),
        'alt': {
            'ar': 'صورة توضيحية لعبوة منتج من Petro Baraka',
            'fr': 'Image d’illustration : emballage produit Petro Baraka',
            'en': 'Illustrative image of a Petro Baraka product pack',
        },
        'title': {
            'ar': 'إطلاق تركيبة جديدة لسوائل الفرامل بمعايير أداء محدّثة',
            'fr': 'Lancement d’une nouvelle formulation de liquide de frein aux performances actualisées',
            'en': 'New brake fluid formulation launched with updated performance standards',
        },
        'p': [
            {'ar': 'تركيبة مصممة لحماية مكونات منظومة الفرملة تحت درجات الحرارة والضغط المختلفة.*',
             'fr': 'Une formulation conçue pour protéger les composants du système de freinage sous différentes températures et pressions.*',
             'en': 'A formulation designed to protect braking system components under varying temperatures and pressures.*'},
            {'ar': 'تُضاف التركيبة الجديدة إلى عائلة سوائل السيارات ضمن الكتالوج التوضيحي، مع التركيز على وضوح المواصفات على العبوة وسهولة اختيار السائل المناسب وفق دليل المالك. تُستبدل الأسماء والمواصفات بالبيانات الرسمية عند اعتمادها.',
             'fr': 'La nouvelle formulation rejoint la famille des liquides automobiles du catalogue de démonstration, avec un accent sur la lisibilité des spécifications sur l’emballage et la facilité de choix du liquide adapté selon le manuel du propriétaire. Noms et spécifications seront remplacés par les données officielles après validation.',
             'en': 'The new formulation joins the automotive fluids family in the demo catalogue, with a focus on clear specifications on the pack and easy selection of the right fluid per the owner’s manual. Names and specifications will be replaced with official data once approved.'},
        ],
    },
    {
        'id': 'article-pro', 'img': 'workshop.jpg', 'w': 1024, 'h': 1024, 'date': '21 NOV 2026 · 3 MIN READ',
        'cat': ('Baraka Pro', 'Baraka Pro', 'Baraka Pro'),
        'alt': {
            'ar': 'صورة توضيحية لورشة صيانة سيارات',
            'fr': 'Image d’illustration : atelier d’entretien automobile',
            'en': 'Illustrative image of a car maintenance workshop',
        },
        'title': {
            'ar': 'Baraka Pro: معايير أوضح لتجربة خدمة السيارات',
            'fr': 'Baraka Pro : des standards plus clairs pour l’expérience de service automobile',
            'en': 'Baraka Pro: clearer standards for the automotive service experience',
        },
        'p': [
            {'ar': 'خطوات عملية جديدة ترتّب رحلة العميل من اختيار الزيت إلى العناية الدورية بالمركبة.*',
             'fr': 'De nouvelles étapes pratiques qui structurent le parcours du client, du choix de l’huile à l’entretien périodique du véhicule.*',
             'en': 'New practical steps that structure the customer journey from oil selection to periodic vehicle care.*'},
            {'ar': 'ترتّب المعايير الجديدة رحلة العميل من استقبال المركبة إلى تسليمها: استقبال واضح، فحص أولي، توصية موثّقة ثم متابعة دورية. المعايير معروضة هنا لأغراض العرض فقط إلى حين اعتمادها رسمياً، والورش المذكورة في صفحة Baraka Pro توضيحية بالكامل.',
             'fr': 'Les nouveaux standards organisent le parcours client, de la réception du véhicule à sa restitution : accueil clair, contrôle initial, recommandation documentée puis suivi périodique. Ces standards sont présentés à titre illustratif jusqu’à leur validation officielle, et les ateliers cités sur la page Baraka Pro sont entièrement fictifs.',
             'en': 'The new standards organise the customer journey from vehicle reception to hand-over: clear welcome, initial inspection, documented recommendation, then periodic follow-up. These standards are shown for illustration only until officially approved, and the workshops listed on the Baraka Pro page are entirely illustrative.'},
        ],
    },
    {
        'id': 'article-network', 'img': 'warehouse-clean.jpg', 'w': 1129, 'h': 860, 'date': '05 DEC 2026 · 2 MIN READ',
        'cat': ('التوزيع', 'Distribution', 'Distribution'),
        'alt': {
            'ar': 'صورة توضيحية لمستودع فيه براميل ومنتجات جاهزة للتوزيع',
            'fr': 'Image d’illustration : entrepôt avec fûts et produits prêts à la distribution',
            'en': 'Illustrative image of a warehouse with drums and distribution-ready products',
        },
        'title': {
            'ar': 'شبكة التوزيع: تصوّر لإمداد أقرب إلى الشركاء',
            'fr': 'Réseau de distribution : une vision d’approvisionnement au plus près des partenaires',
            'en': 'Distribution network: a vision for supply closer to partners',
        },
        'p': [
            {'ar': 'يستعرض هذا الخبر التوضيحي تصوراً لتوسيع شبكة التوزيع بحيث تشمل نقاط إمداد إضافية تقرّب المنتجات من الشركاء الصناعيين والموزعين، مع الحفاظ على شروط التخزين والتداول.*',
             'fr': 'Cet article de démonstration présente une vision d’extension du réseau de distribution, avec des points d’approvisionnement supplémentaires rapprochant les produits des partenaires industriels et distributeurs, tout en préservant les conditions de stockage et de manutention.*',
             'en': 'This demo article outlines a vision for extending the distribution network with additional supply points that bring products closer to industrial partners and distributors, while preserving storage and handling conditions.*'},
            {'ar': 'تُحدَّد مدن التغطية والمواعيد الزمنية لاحقاً وفق البيانات الرسمية؛ لا يعرض هذا الخبر أي أرقام أو التزامات مؤكدة.',
             'fr': 'Les villes couvertes et les échéances seront précisées ultérieurement à partir des données officielles ; cet article n’avance aucun chiffre ni engagement ferme.',
             'en': 'Coverage cities and timelines will be specified later based on official data; this article makes no confirmed figures or commitments.'},
        ],
    },
]


def news_section(lang):
    cards = ''
    for i, art in enumerate(ARTICLES, 1):
        paras = ''.join(f'<p>{p[lang]}</p>' for p in art['p'])
        cards += (
            f'<article class="article-card" id="{art["id"]}" data-reveal>'
            '<div class="article-card__media">'
            f'<img src="{art["img"]}" width="{art["w"]}" height="{art["h"]}" alt="{art["alt"][lang]}" loading="lazy">'
            f'<span class="news__cat">{art["cat"][IDX[lang]]}</span>'
            f'<span class="news__demo">{pick(lang, "خبر توضيحي", "Article de démonstration", "Demo article")}</span>'
            '</div>'
            '<div class="article-card__body">'
            f'<p class="news__meta mono" dir="ltr">{art["date"]}</p>'
            f'<h2>{art["title"][lang]}</h2>'
            f'{paras}'
            f'<span class="article-card__foot" dir="ltr">DEMO ARTICLE / {i:02d}</span>'
            '</div></article>'
        )
    return (
        '<section class="section news-page" id="news" aria-labelledby="news-title">'
        '<div class="container">'
        + sec_head(
            meta('06', 'NEWS & MEDIA', pick(lang, 'الأخبار والفعاليات', 'Actualités et événements', 'News & events')),
            pick(lang,
                 'أخبار <em>توضيحية.</em>',
                 'Des actualités <em>de démonstration.</em>',
                 'Demo <em>news.</em>'),
            'news-title',
            pick(lang,
                 'تعرض هذه الصفحة هيكل قسم الأخبار بمقالات توضيحية. ستُستبدل العناوين والتواريخ والصور والنصوص بالأخبار الرسمية فور تسلّمها.',
                 'Cette page présente la structure de la rubrique actualités avec des articles de démonstration. Titres, dates, images et textes seront remplacés par les actualités officielles dès réception.',
                 'This page shows the news section structure with demo articles. Titles, dates, images and copy will be replaced by official news as soon as it is supplied.'),
        )
        + f'<div class="news-list">{cards}</div>'
        + f'<p class="news__note" data-reveal><sup>*</sup> {pick(lang, "جميع المقالات والصور والتواريخ المعروضة توضيحية ولأغراض التصميم فقط.", "Tous les articles, images et dates affichés sont illustratifs et destinés à la conception uniquement.", "All articles, images and dates shown are illustrative and for design purposes only.")}</p>'
        '</div></section>'
    )


def band_news(lang):
    return band(lang, 'STAY CONNECTED',
                pick(lang, 'هل لديكم سؤال صحفي أو طلب معلومات؟', 'Une question presse ou une demande d’information ?', 'A press question or information request?'),
                pick(lang, 'تواصلوا مع فريق Petro Baraka عبر نموذج التواصل، مع اختيار «استفسار عام» كموضوع للرسالة.', 'Contactez l’équipe Petro Baraka via le formulaire de contact, en choisissant « Demande générale » comme objet.', 'Reach the Petro Baraka team via the contact form, choosing “General enquiry” as the subject.'),
                [('contact.html?subject=general#contact-form', pick(lang, 'تواصل معنا', 'Nous contacter', 'Contact us'), 'btn btn--dark'),
                 ('baraka-pro.html', pick(lang, 'اكتشف Baraka Pro', 'Découvrir Baraka Pro', 'Discover Baraka Pro'), 'btn btn--outline')])


# ---------------------------------------------------------------------------
# Baraka Pro page — workshop locator
# ---------------------------------------------------------------------------
def locator_section(lang):
    i = IDX[lang]
    w_opts = f'<option value="">{pick(lang, "كل الولايات", "Toutes les wilayas", "All wilayas")}</option>'
    for code, names in WILAYAS.items():
        w_opts += f'<option value="{code}">{names[i]}</option>'
    s_opts = f'<option value="">{pick(lang, "كل الخدمات", "Tous les services", "All services")}</option>'
    for code, names in SERVICES.items():
        s_opts += f'<option value="{code}">{names[i]}</option>'
    return (
        '<section class="section locator" id="locator" aria-labelledby="locator-title">'
        '<div class="container">'
        + sec_head(
            meta('07', 'WORKSHOP LOCATOR', pick(lang, 'محدد الورش', 'Localisateur d’ateliers', 'Workshop locator')),
            pick(lang,
                 'اعثر على ورشة <em>Baraka Pro قريبة منك.</em>',
                 'Trouvez un <em>atelier Baraka Pro près de vous.</em>',
                 'Find a <em>Baraka Pro workshop near you.</em>'),
            'locator-title',
            pick(lang,
                 'حدّد الولاية والخدمة المطلوبة لاستعراض الورش التوضيحية، ثم اطلب موعداً عبر نموذج التواصل. جميع الورش المعروضة وهمية لأغراض التصميم.',
                 'Choisissez la wilaya et le service souhaité pour parcourir les ateliers de démonstration, puis demandez un rendez-vous via le formulaire de contact. Tous les ateliers affichés sont fictifs, à but de conception.',
                 'Select the wilaya and the service you need to browse demo workshops, then request an appointment through the contact form. All workshops shown are fictional, for design purposes.'),
        )
        + '<div class="locator__bar" data-reveal>'
        '<div class="locator__filters">'
        '<label class="field">'
        f'<span class="field__label">{pick(lang, "الولاية", "Wilaya", "Wilaya")}</span>'
        f'<span class="field__control"><select id="loc-wilaya" name="wilaya">{w_opts}</select></span>'
        '</label>'
        '<label class="field">'
        f'<span class="field__label">{pick(lang, "الخدمة", "Service", "Service")}</span>'
        f'<span class="field__control"><select id="loc-service" name="service">{s_opts}</select></span>'
        '</label>'
        '</div>'
        '<p class="locator__count" id="locator-count" role="status" aria-live="polite"></p>'
        '</div>'
        '<div class="loc-grid" id="locator-results" data-reveal></div>'
        f'<p class="locator__note" data-reveal>{pick(lang, "الورش المعروضة توضيحية بالكامل (أسماء وعناوين متخيّلة) ولا تمثّل مواقع حقيقية ولا تحتوي على أرقام هاتف. تُستبدل بالبيانات الرسمية للورش المعتمدة بعد اعتمادها، ويمكن ربطها لاحقاً بقاعدة بيانات حقيقية دون تغيير التصميم.", "Les ateliers affichés sont entièrement fictifs (noms et adresses imaginaires) : ils ne représentent aucun lieu réel et ne contiennent aucun numéro de téléphone. Ils seront remplacés par les données officielles des ateliers agréés, et pourront ensuite être reliés à une base de données réelle sans changer le design.", "The workshops shown are entirely illustrative (fictional names and addresses); they do not represent real locations and contain no phone numbers. They will be replaced by official approved-workshop data and can later be connected to a real database without changing the design.")}</p>'
        '</div></section>'
    )


def band_pro(lang):
    return band(lang, 'BOOK A SERVICE',
                pick(lang, 'جاهز لطلب موعد في ورشة Baraka Pro؟', 'Prêt à demander un rendez-vous dans un atelier Baraka Pro ?', 'Ready to request an appointment at a Baraka Pro workshop?'),
                pick(lang, 'اختر ورشة من القائمة أعلاه ثم اضغط «اطلب موعداً»، وسيُعبَّأ نموذج التواصل تلقائياً باسم الورشة المختارة.', 'Choisissez un atelier ci-dessus puis cliquez sur « Demander un rendez-vous » : le formulaire de contact sera prérempli avec l’atelier sélectionné.', 'Pick a workshop above and click “Request an appointment”; the contact form will be pre-filled with the selected workshop.'),
                [('contact.html?subject=baraka-pro#contact-form', pick(lang, 'اطلب موعداً', 'Demander un rendez-vous', 'Request an appointment'), 'btn btn--dark'),
                 ('products.html#zit-bladi', pick(lang, 'اعرف الزيت المناسب', 'Trouver l’huile adaptée', 'Find the right oil'), 'btn btn--outline')])


# ---------------------------------------------------------------------------
# Contact page
# ---------------------------------------------------------------------------
INFO_ICONS = {
    'pin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s7-5.6 7-11a7 7 0 1 0-14 0c0 5.4 7 11 7 11z"/><circle cx="12" cy="10" r="2.6"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2.2 2A16 16 0 0 1 3 6.2 2 2 0 0 1 5 4z"/></svg>',
    'mail': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6.5 12 13l8.5-6.5"/></svg>',
    'clock': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5.2l3.4 2"/></svg>',
}


def info_card(kind, label, strong_html, small):
    return (
        '<div class="info-card">'
        f'<span class="info-card__ico" aria-hidden="true">{INFO_ICONS[kind]}</span>'
        '<div>'
        f'<span class="info-card__label">{label}</span>'
        f'<strong>{strong_html}</strong>'
        f'<small>{small}</small>'
        '</div></div>'
    )


def contact_page(lang):
    info = ''.join([
        info_card('pin',
                  pick(lang, 'المقر (عنوان توضيحي)', 'Siège (adresse illustrative)', 'Head office (illustrative address)'),
                  pick(lang, 'الجزائر — عنوان توضيحي', 'Alger — adresse illustrative', 'Algiers — illustrative address'),
                  pick(lang, 'يُستبدل بالعنوان الرسمي للمقر الرئيسي.', 'À remplacer par l’adresse officielle du siège.', 'To be replaced by the official head-office address.')),
        info_card('phone',
                  pick(lang, 'الهاتف (رقم توضيحي)', 'Téléphone (numéro illustratif)', 'Phone (illustrative number)'),
                  '<span dir="ltr">+213 (0) 00 00 00 00</span>',
                  pick(lang, 'رقم توضيحي — يُستبدل بالرقم الرسمي.', 'Numéro de démonstration — à remplacer par le numéro officiel.', 'Demo number — to be replaced by the official number.')),
        info_card('mail',
                  pick(lang, 'البريد الإلكتروني (توضيحي)', 'E-mail (illustratif)', 'Email (illustrative)'),
                  '<a href="mailto:contact@petrobaraka.example" dir="ltr">contact@petrobaraka.example</a>',
                  pick(lang, 'بريد توضيحي — النطاق ‎.example محجوز للتوضيح.', 'E-mail de démonstration — le domaine .example est réservé à l’illustration.', 'Demo email — the .example domain is reserved for illustration.')),
        info_card('clock',
                  pick(lang, 'أوقات العمل (توضيحية)', 'Horaires (illustratifs)', 'Opening hours (illustrative)'),
                  pick(lang, 'الأحد – الخميس: 08:00 – 17:00', 'Dimanche – Jeudi : 08h00 – 17h00', 'Sunday – Thursday: 08:00 – 17:00'),
                  pick(lang, 'تُحدَّد الأوقات الرسمية لاحقاً.', 'Les horaires officiels seront précisés ultérieurement.', 'Official hours will be confirmed later.')),
    ])
    info_note = pick(lang,
                     'جميع بيانات التواصل أعلاه توضيحية ولا تمثّل قنوات رسمية. النموذج جاهز للربط بخدمة إرسال حقيقية عبر <code>assets/js/config.js</code>؛ وإلى حين الربط يعمل في وضع تجريبي ولا يرسل أي بيانات.',
                     'Toutes les coordonnées ci-dessus sont illustratives et ne constituent pas des canaux officiels. Le formulaire est prêt à être relié à un service d’envoi réel via <code>assets/js/config.js</code> ; en attendant, il fonctionne en mode démonstration et n’envoie aucune donnée.',
                     'All contact details above are illustrative and are not official channels. The form is ready to connect to a real submission service via <code>assets/js/config.js</code>; until then it runs in demo mode and sends no data.')

    subjects = [
        ('general', pick(lang, 'استفسار عام', 'Demande générale', 'General enquiry')),
        ('quote', pick(lang, 'طلب عرض سعر', 'Demande de devis', 'Quote request')),
        ('partnership', pick(lang, 'طلب شراكة', 'Demande de partenariat', 'Partnership request')),
        ('distribution', pick(lang, 'شراكة توزيع', 'Partenariat de distribution', 'Distribution partnership')),
        ('baraka-pro', pick(lang, 'Baraka Pro / موعد ورشة', 'Baraka Pro / Rendez-vous atelier', 'Baraka Pro / Workshop appointment')),
        ('docs', pick(lang, 'وثائق فنية (TDS / SDS / كتالوج)', 'Documentation technique (TDS / SDS / catalogue)', 'Technical documents (TDS / SDS / catalogue)')),
        ('careers', pick(lang, 'التوظيف', 'Recrutement', 'Careers')),
    ]
    subj_opts = f'<option value="" selected disabled>{pick(lang, "اختر الموضوع…", "Choisissez un objet…", "Choose a subject…")}</option>'
    for val, label in subjects:
        subj_opts += f'<option value="{val}">{label}</option>'

    err_aria = pick(lang, 'نص الخطأ', 'Message d’erreur', 'Error message')
    form = (
        '<form id="contact-form" class="form" novalidate>'
        '<div class="form-grid">'
        '<div class="fld"><label class="fld__label" for="cf-name">'
        f'{pick(lang, "الاسم الكامل", "Nom complet", "Full name")} <span class="req" aria-hidden="true">*</span></label>'
        f'<input type="text" id="cf-name" name="name" autocomplete="name" required aria-required="true" aria-describedby="cf-name-err" placeholder="{pick(lang, "الاسم واللقب", "Prénom et nom", "First and last name")}">'
        f'<span class="fld__err" id="cf-name-err" aria-live="polite"></span></div>'
        '<div class="fld"><label class="fld__label" for="cf-email">'
        f'{pick(lang, "البريد الإلكتروني", "Adresse e-mail", "Email address")} <span class="req" aria-hidden="true">*</span></label>'
        '<input type="email" id="cf-email" name="email" autocomplete="email" required aria-required="true" aria-describedby="cf-email-err" dir="ltr" placeholder="name@example.com">'
        f'<span class="fld__err" id="cf-email-err" aria-live="polite"></span></div>'
        '<div class="fld"><label class="fld__label" for="cf-phone">'
        f'{pick(lang, "الهاتف (اختياري)", "Téléphone (facultatif)", "Phone (optional)")}</label>'
        '<input type="tel" id="cf-phone" name="phone" autocomplete="tel" dir="ltr" placeholder="+213 (0) …">'
        f'<span class="fld__err" id="cf-phone-err" aria-live="polite"></span></div>'
        '<div class="fld"><label class="fld__label" for="cf-company">'
        f'{pick(lang, "الشركة / المؤسسة (اختياري)", "Société / organisation (facultatif)", "Company / organisation (optional)")}</label>'
        '<input type="text" id="cf-company" name="company" autocomplete="organization">'
        f'<span class="fld__err" id="cf-company-err" aria-live="polite"></span></div>'
        '<div class="fld fld--full"><label class="fld__label" for="cf-subject">'
        f'{pick(lang, "موضوع الرسالة", "Objet du message", "Message subject")} <span class="req" aria-hidden="true">*</span></label>'
        f'<span class="fld__select"><select id="cf-subject" name="subject" required aria-required="true" aria-describedby="cf-subject-err">{subj_opts}</select></span>'
        f'<span class="fld__err" id="cf-subject-err" aria-live="polite"></span></div>'
        '<div class="fld fld--full"><label class="fld__label" for="cf-message">'
        f'{pick(lang, "الرسالة", "Message", "Message")} <span class="req" aria-hidden="true">*</span></label>'
        f'<textarea id="cf-message" name="message" rows="6" required aria-required="true" aria-describedby="cf-message-err" placeholder="{pick(lang, "اكتب رسالتك هنا…", "Rédigez votre message ici…", "Write your message here…")}"></textarea>'
        f'<span class="fld__err" id="cf-message-err" aria-live="polite"></span></div>'
        '<div class="fld fld--check fld--full">'
        '<input type="checkbox" id="cf-consent" name="consent" required aria-required="true" aria-describedby="cf-consent-err">'
        '<span class="fld__checkwrap"><label class="fld__checktext" for="cf-consent">'
        + pick(lang,
               'أوافق على استخدام بياناتي للرد على استفساري. (نص توضيحي — يُستبدل بسياسة الخصوصية الرسمية.)',
               'J’accepte que mes données soient utilisées pour répondre à ma demande. (Texte de démonstration — à remplacer par la politique de confidentialité officielle.)',
               'I agree that my details may be used to answer my enquiry. (Demo text — to be replaced by the official privacy policy.)')
        + f'</label><span class="fld__err" id="cf-consent-err" aria-live="polite" aria-label="{err_aria}"></span></span></div>'
        '</div>'
        '<div class="hp-field" aria-hidden="true"><label for="cf-website">Website</label><input type="text" id="cf-website" name="website" tabindex="-1" autocomplete="off"></div>'
        '<div class="form-actions">'
        f'<button type="submit" class="btn btn--red"><span>{pick(lang, "إرسال الرسالة", "Envoyer le message", "Send message")}</span>{ARROW}</button>'
        f'<small>{pick(lang, "لا ترسل هذه النسخة التجريبية أي بيانات فعلياً. الحقول المعلَّمة بـ * إلزامية.", "Cette version de démonstration n’envoie aucune donnée réelle. Les champs marqués * sont obligatoires.", "This demo version does not actually send any data. Fields marked * are required.")}</small>'
        '</div>'
        '<div class="form-status" id="contact-status" role="status" aria-live="polite" hidden></div>'
        '</form>'
    )

    form_card = (
        '<div class="form-card" data-reveal>'
        '<div class="form-card__head">'
        f'<h2 id="form-title">{pick(lang, "أرسل لنا رسالة", "Écrivez-nous", "Send us a message")}</h2>'
        f'<span class="form-card__flag">{pick(lang, "نموذج تجريبي — جاهز للربط", "Formulaire de démo — prêt à connecter", "Demo form — ready to connect")}</span>'
        '</div>'
        + form +
        '</div>'
    )

    return (
        '<section class="section contact-sec" aria-labelledby="contact-info-title">'
        '<div class="container">'
        '<div class="contact-grid">'
        '<div data-reveal>'
        + sec_head(
            meta('06', 'GET IN TOUCH', pick(lang, 'بيانات التواصل', 'Coordonnées', 'Contact details')),
            pick(lang, 'قنوات التواصل <em>التوضيحية.</em>', 'Des canaux de contact <em>illustratifs.</em>', 'Illustrative <em>contact channels.</em>'),
            'contact-info-title',
        )
        + f'<div class="contact-info">{info}</div>'
        + f'<p class="info-note">{info_note}</p>'
        '</div>'
        + form_card +
        '</div></div></section>'
    )
