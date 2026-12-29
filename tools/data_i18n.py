# -*- coding: utf-8 -*-
"""Runtime data for main.js (products, finder, workshops, UI messages) in AR / FR / EN.
tools/build.py serialises these into assets/js/i18n-<lang>.js -> window.PB_I18N.
"""

LANGS = ['ar', 'fr', 'en']

# ---------------------------------------------------------------------------
# Product catalogue (demo data — every string is illustrative)
# ---------------------------------------------------------------------------
_SPECS_PALETTE = {}  # palette/shape stay language-independent

def _p(pid, name, en, desc, specs, size, shape, palette, packCode, packSub):
    return dict(id=pid, name=name, en=en, desc=desc, specs=specs, size=size,
                shape=shape, palette=palette, packCode=packCode, packSub=packSub)


PRODUCTS = {
    'ar': {
        'engine': [
            _p('PB-E01', 'بركة سينثيتيك 5W-30', 'BARAKA SYNTHETIC 5W-30',
               'زيت محرك اصطناعي كامل، مصمم لحماية المحركات الحديثة والحفاظ على أدائها تحت ظروف التشغيل المختلفة.*',
               ['SAE 5W-30', 'API SP'], '5L', 'bottle', 'green', '5W-30', 'FULL SYNTHETIC'),
            _p('PB-E02', 'بركة بريميوم 10W-40', 'BARAKA PREMIUM 10W-40',
               'زيت نصف اصطناعي لمحركات البنزين والديزل، يجمع بين سهولة التشغيل وثبات الخصائص الحرارية.*',
               ['SAE 10W-40', 'ACEA A3/B4'], '5L', 'bottle', 'red', '10W-40', 'SEMI SYNTHETIC'),
            _p('PB-E03', 'بركة ديزل 15W-40', 'BARAKA DIESEL 15W-40',
               'زيت متعدد الدرجات لمحركات الديزل والمركبات النفعية العاملة تحت أحمال مرتفعة ومسافات طويلة.*',
               ['SAE 15W-40', 'API CI-4'], '20L', 'canister', 'gold', '15W-40', 'DIESEL ENGINE'),
        ],
        'industrial': [
            _p('PB-I01', 'هيدروليك HV 46', 'HYDRAULIC HV 46',
               'زيت هيدروليكي متعدد الدرجات يناسب الأنظمة العاملة تحت ضغوط متغيرة وتقلبات حرارية واسعة.*',
               ['ISO VG 46', 'DIN HVLP'], '20L', 'canister', 'teal', 'HV 46', 'HYDRAULIC OIL'),
            _p('PB-I02', 'زيت تروس EP 220', 'GEAR OIL EP 220',
               'زيت تروس صناعي شديد التحمل، يوفر طبقة حماية قوية للتروس والمحامل تحت الأحمال الصدمية.*',
               ['ISO VG 220', 'API GL-5'], '20L', 'canister', 'green', 'EP 220', 'GEAR OIL'),
            _p('PB-I03', 'زيت ضواغط 68', 'COMPRESSOR OIL 68',
               'زيت مخصص لضواغط الهواء الصناعية، يساعد على تقليل الاحتكاك وثبات الأداء أثناء التشغيل المستمر.*',
               ['ISO VG 68', 'DIN 51506'], '20L', 'canister', 'gold', 'VG 68', 'COMPRESSOR'),
        ],
        'greases': [
            _p('PB-G01', 'شحم متعدد EP 2', 'MULTI-PURPOSE GREASE EP 2',
               'شحم ليثيوم متعدد الاستخدامات للمحامل والمفاصل، مناسب للتطبيقات الصناعية والمركبات.*',
               ['NLGI 2', 'EP ADDITIVES'], '400g', 'tub', 'red', 'EP 2', 'MULTI-PURPOSE'),
            _p('PB-G02', 'شحم ليثيوم معقّد EP 3', 'LITHIUM COMPLEX GREASE EP 3',
               'شحم ليثيوم معقّد بثبات حراري مرتفع، موجه للمحامل العاملة في درجات حرارة وأحمال قاسية.*',
               ['NLGI 3', 'HIGH TEMP'], '1kg', 'tub', 'amber', 'EP 3', 'LITHIUM COMPLEX'),
            _p('PB-G03', 'شحم صناعي ثقيل', 'HEAVY DUTY INDUSTRIAL GREASE',
               'شحم صناعي للخدمة الشاقة في المعدات الثقيلة والآلات الصناعية المعرضة للرطوبة والغبار.*',
               ['NLGI 2', 'CALCIUM SULFONATE'], '18kg', 'tub', 'green', 'HD 2', 'INDUSTRIAL GREASE'),
        ],
        'fluids': [
            _p('PB-F01', 'سائل الفرامل DOT 3', 'BRAKE FLUID DOT 3',
               'سائل فرامل يحمي مكونات المنظومة من التآكل وارتفاع درجات الحرارة، مناسب للسيارات السياحية والنفعية.*',
               ['DOT 3', 'FMVSS 116'], '0.5L', 'bottle', 'amber', 'DOT 3', 'BRAKE FLUID'),
            _p('PB-F02', 'سائل تبريد \u2066G12+\u2069', 'COOLANT G12+',
               'سائل تبريد جاهز للاستخدام يحمي دائرة التبريد من التجمد والتآكل وتراكم الرواسب.*',
               ['G12+', '-37°C'], '4L', 'canister', 'teal', 'G12+', 'COOLANT'),
            _p('PB-F03', 'سائل غسيل الزجاج \u2066-20°C\u2069', 'WASHER FLUID -20°C',
               'سائل تنظيف للزجاج الأمامي والمصابيح، يزيل الأوساخ والآثار الدهنية ويحافظ على وضوح الرؤية.*',
               ['-20°C', 'READY TO USE'], '1L', 'bottle', 'teal', '-20°C', 'WASHER FLUID'),
        ],
    },
    'fr': {
        'engine': [
            _p('PB-E01', 'Baraka Synthetic 5W-30', 'BARAKA SYNTHETIC 5W-30',
               "Huile moteur 100 % synthétique, conçue pour protéger les moteurs modernes et préserver leurs performances dans les différentes conditions de fonctionnement.*",
               ['SAE 5W-30', 'API SP'], '5L', 'bottle', 'green', '5W-30', 'FULL SYNTHETIC'),
            _p('PB-E02', 'Baraka Premium 10W-40', 'BARAKA PREMIUM 10W-40',
               "Huile semi-synthétique pour moteurs essence et diesel, alliant facilité de fonctionnement et stabilité des propriétés thermiques.*",
               ['SAE 10W-40', 'ACEA A3/B4'], '5L', 'bottle', 'red', '10W-40', 'SEMI SYNTHETIC'),
            _p('PB-E03', 'Baraka Diesel 15W-40', 'BARAKA DIESEL 15W-40',
               "Huile multigrade pour moteurs diesel et véhicules utilitaires travaillant sous fortes charges et sur de longues distances.*",
               ['SAE 15W-40', 'API CI-4'], '20L', 'canister', 'gold', '15W-40', 'DIESEL ENGINE'),
        ],
        'industrial': [
            _p('PB-I01', 'Huile hydraulique HV 46', 'HYDRAULIC HV 46',
               "Huile hydraulique multigrade adaptée aux systèmes fonctionnant sous pressions variables et fortes variations thermiques.*",
               ['ISO VG 46', 'DIN HVLP'], '20L', 'canister', 'teal', 'HV 46', 'HYDRAULIC OIL'),
            _p('PB-I02', 'Huile pour engrenages EP 220', 'GEAR OIL EP 220',
               "Huile pour engrenages industriels haute résistance, offrant une couche de protection solide aux engrenages et roulements sous charges par chocs.*",
               ['ISO VG 220', 'API GL-5'], '20L', 'canister', 'green', 'EP 220', 'GEAR OIL'),
            _p('PB-I03', 'Huile pour compresseurs 68', 'COMPRESSOR OIL 68',
               "Huile destinée aux compresseurs d'air industriels, contribuant à réduire le frottement et à maintenir des performances stables en fonctionnement continu.*",
               ['ISO VG 68', 'DIN 51506'], '20L', 'canister', 'gold', 'VG 68', 'COMPRESSOR'),
        ],
        'greases': [
            _p('PB-G01', 'Graisse multifonction EP 2', 'MULTI-PURPOSE GREASE EP 2',
               "Graisse au lithium polyvalente pour roulements et articulations, adaptée aux applications industrielles et automobiles.*",
               ['NLGI 2', 'ADDITIFS EP'], '400g', 'tub', 'red', 'EP 2', 'MULTI-PURPOSE'),
            _p('PB-G02', 'Graisse complexe lithium EP 3', 'LITHIUM COMPLEX GREASE EP 3',
               "Graisse au complexe de lithium à haute stabilité thermique, destinée aux roulements fonctionnant à températures et charges sévères.*",
               ['NLGI 3', 'HAUTE TEMP.'], '1kg', 'tub', 'amber', 'EP 3', 'LITHIUM COMPLEX'),
            _p('PB-G03', 'Graisse industrielle lourde', 'HEAVY DUTY INDUSTRIAL GREASE',
               "Graisse industrielle pour service sévère sur engins lourds et machines exposées à l'humidité et à la poussière.*",
               ['NLGI 2', 'SULFONATE DE CALCIUM'], '18kg', 'tub', 'green', 'HD 2', 'INDUSTRIAL GREASE'),
        ],
        'fluids': [
            _p('PB-F01', 'Liquide de frein DOT 3', 'BRAKE FLUID DOT 3',
               "Liquide de frein protégeant les composants du système de la corrosion et des températures élevées, adapté aux voitures particulières et utilitaires.*",
               ['DOT 3', 'FMVSS 116'], '0.5L', 'bottle', 'amber', 'DOT 3', 'BRAKE FLUID'),
            _p('PB-F02', 'Liquide de refroidissement G12+', 'COOLANT G12+',
               "Liquide de refroidissement prêt à l'emploi qui protège le circuit du gel, de la corrosion et des dépôts.*",
               ['G12+', '-37°C'], '4L', 'canister', 'teal', 'G12+', 'COOLANT'),
            _p('PB-F03', 'Liquide lave-glace -20°C', 'WASHER FLUID -20°C',
               "Liquide de nettoyage pour pare-brise et phares, éliminant salissures et traces grasses pour préserver la visibilité.*",
               ['-20°C', "PRÊT À L'EMPLOI"], '1L', 'bottle', 'teal', '-20°C', 'WASHER FLUID'),
        ],
    },
    'en': {
        'engine': [
            _p('PB-E01', 'Baraka Synthetic 5W-30', 'BARAKA SYNTHETIC 5W-30',
               "Fully synthetic engine oil designed to protect modern engines and sustain performance under varying operating conditions.*",
               ['SAE 5W-30', 'API SP'], '5L', 'bottle', 'green', '5W-30', 'FULL SYNTHETIC'),
            _p('PB-E02', 'Baraka Premium 10W-40', 'BARAKA PREMIUM 10W-40',
               "Semi-synthetic oil for petrol and diesel engines, combining easy operation with stable thermal properties.*",
               ['SAE 10W-40', 'ACEA A3/B4'], '5L', 'bottle', 'red', '10W-40', 'SEMI SYNTHETIC'),
            _p('PB-E03', 'Baraka Diesel 15W-40', 'BARAKA DIESEL 15W-40',
               "Multigrade oil for diesel engines and light commercial vehicles operating under heavy loads and long distances.*",
               ['SAE 15W-40', 'API CI-4'], '20L', 'canister', 'gold', '15W-40', 'DIESEL ENGINE'),
        ],
        'industrial': [
            _p('PB-I01', 'Hydraulic Oil HV 46', 'HYDRAULIC HV 46',
               "Multigrade hydraulic oil suited to systems operating under variable pressures and wide thermal swings.*",
               ['ISO VG 46', 'DIN HVLP'], '20L', 'canister', 'teal', 'HV 46', 'HYDRAULIC OIL'),
            _p('PB-I02', 'Gear Oil EP 220', 'GEAR OIL EP 220',
               "Heavy-duty industrial gear oil providing a strong protective layer for gears and bearings under shock loads.*",
               ['ISO VG 220', 'API GL-5'], '20L', 'canister', 'green', 'EP 220', 'GEAR OIL'),
            _p('PB-I03', 'Compressor Oil 68', 'COMPRESSOR OIL 68',
               "Oil formulated for industrial air compressors, helping reduce friction and maintain stable performance in continuous operation.*",
               ['ISO VG 68', 'DIN 51506'], '20L', 'canister', 'gold', 'VG 68', 'COMPRESSOR'),
        ],
        'greases': [
            _p('PB-G01', 'Multi-Purpose Grease EP 2', 'MULTI-PURPOSE GREASE EP 2',
               "Lithium multi-purpose grease for bearings and joints, suitable for industrial and automotive applications.*",
               ['NLGI 2', 'EP ADDITIVES'], '400g', 'tub', 'red', 'EP 2', 'MULTI-PURPOSE'),
            _p('PB-G02', 'Lithium Complex Grease EP 3', 'LITHIUM COMPLEX GREASE EP 3',
               "Lithium complex grease with high thermal stability, for bearings operating under severe temperatures and loads.*",
               ['NLGI 3', 'HIGH TEMP'], '1kg', 'tub', 'amber', 'EP 3', 'LITHIUM COMPLEX'),
            _p('PB-G03', 'Heavy-Duty Industrial Grease', 'HEAVY DUTY INDUSTRIAL GREASE',
               "Industrial grease for heavy-duty service in heavy equipment and machinery exposed to moisture and dust.*",
               ['NLGI 2', 'CALCIUM SULFONATE'], '18kg', 'tub', 'green', 'HD 2', 'INDUSTRIAL GREASE'),
        ],
        'fluids': [
            _p('PB-F01', 'Brake Fluid DOT 3', 'BRAKE FLUID DOT 3',
               "Brake fluid protecting system components from corrosion and high temperatures, suitable for passenger and commercial vehicles.*",
               ['DOT 3', 'FMVSS 116'], '0.5L', 'bottle', 'amber', 'DOT 3', 'BRAKE FLUID'),
            _p('PB-F02', 'Coolant G12+', 'COOLANT G12+',
               "Ready-to-use coolant protecting the cooling circuit against freezing, corrosion and deposits.*",
               ['G12+', '-37°C'], '4L', 'canister', 'teal', 'G12+', 'COOLANT'),
            _p('PB-F03', 'Washer Fluid -20°C', 'WASHER FLUID -20°C',
               "Screen and headlight washer fluid that removes dirt and greasy residue while keeping visibility clear.*",
               ['-20°C', 'READY TO USE'], '1L', 'bottle', 'teal', '-20°C', 'WASHER FLUID'),
        ],
    },
}

FINDER = {
    'ar': {
        'petrol': {'name': 'بركة سينثيتيك 5W-30', 'desc': 'زيت محرك اصطناعي كامل — مناسب لمحركات البنزين الحديثة ومتطلبات الأداء العالية.*'},
        'diesel': {'name': 'بركة ديزل 15W-40', 'desc': 'زيت محرك متعدد الدرجات — مناسب لمحركات الديزل والمركبات النفعية ومسافات التشغيل الطويلة.*'},
    },
    'fr': {
        'petrol': {'name': 'Baraka Synthetic 5W-30', 'desc': 'Huile moteur 100 % synthétique — adaptée aux moteurs essence modernes et aux exigences de haute performance.*'},
        'diesel': {'name': 'Baraka Diesel 15W-40', 'desc': 'Huile moteur multigrade — adaptée aux moteurs diesel, aux véhicules utilitaires et aux longs trajets.*'},
    },
    'en': {
        'petrol': {'name': 'Baraka Synthetic 5W-30', 'desc': 'Fully synthetic engine oil — suited to modern petrol engines and high-performance requirements.*'},
        'diesel': {'name': 'Baraka Diesel 15W-40', 'desc': 'Multigrade engine oil — suited to diesel engines, light commercial vehicles and long operating distances.*'},
    },
}

# ---------------------------------------------------------------------------
# Workshop locator — illustrative workshops only (no real addresses / phones)
# ---------------------------------------------------------------------------
WILAYAS = {
    'alger': ('الجزائر', 'Alger', 'Algiers'),
    'oran': ('وهران', 'Oran', 'Oran'),
    'constantine': ('قسنطينة', 'Constantine', 'Constantine'),
    'setif': ('سطيف', 'Sétif', 'Setif'),
    'annaba': ('عنابة', 'Annaba', 'Annaba'),
    'blida': ('البليدة', 'Blida', 'Blida'),
    'bejaia': ('بجاية', 'Béjaïa', 'Bejaia'),
}

SERVICES = {
    'oil': ('تغيير الزيت', 'Vidange', 'Oil change'),
    'filters': ('الفلاتر', 'Filtres', 'Filters'),
    'diagnostics': ('الفحص والتشخيص', 'Diagnostic', 'Diagnostics'),
    'maintenance': ('الصيانة الدورية', 'Entretien périodique', 'Scheduled maintenance'),
}

_WORKSHOP_ROWS = [
    # id, wilaya, ar name, fr name, en name, ar address, fr address, en address, services
    ('w01', 'alger', 'Baraka Pro — ورشة الجزائر الوسطى', 'Baraka Pro — Atelier Alger-Centre', 'Baraka Pro — Algiers Central Workshop',
     'شارع توضيحي، الجزائر الوسطى', 'Rue illustrative, Alger-Centre', 'Illustrative street, Algiers Centre',
     ['oil', 'filters', 'diagnostics', 'maintenance']),
    ('w02', 'alger', 'Baraka Pro — ورشة باب الزوار', 'Baraka Pro — Atelier Bab Ezzouar', 'Baraka Pro — Bab Ezzouar Workshop',
     'المنطقة الصناعية (عنوان توضيحي)، باب الزوار', 'Zone industrielle (adresse illustrative), Bab Ezzouar', 'Industrial zone (illustrative address), Bab Ezzouar',
     ['oil', 'filters', 'diagnostics']),
    ('w03', 'oran', 'Baraka Pro — ورشة وهران', 'Baraka Pro — Atelier Oran', 'Baraka Pro — Oran Workshop',
     'حي بير الجير (عنوان توضيحي)، وهران', 'Quartier Bir El Djir (adresse illustrative), Oran', 'Bir El Djir district (illustrative address), Oran',
     ['oil', 'filters', 'diagnostics', 'maintenance']),
    ('w04', 'constantine', 'Baraka Pro — ورشة علي منجلي', 'Baraka Pro — Atelier Ali Mendjeli', 'Baraka Pro — Ali Mendjeli Workshop',
     'المدينة الجديدة علي منجلي (عنوان توضيحي)، قسنطينة', 'Nouvelle ville Ali Mendjeli (adresse illustrative), Constantine', 'Ali Mendjeli new town (illustrative address), Constantine',
     ['oil', 'filters', 'maintenance']),
    ('w05', 'setif', 'Baraka Pro — ورشة سطيف', 'Baraka Pro — Atelier Sétif', 'Baraka Pro — Setif Workshop',
     'المنطقة الصناعية (عنوان توضيحي)، سطيف', 'Zone industrielle (adresse illustrative), Sétif', 'Industrial zone (illustrative address), Setif',
     ['oil', 'diagnostics', 'maintenance']),
    ('w06', 'annaba', 'Baraka Pro — ورشة عنابة', 'Baraka Pro — Atelier Annaba', 'Baraka Pro — Annaba Workshop',
     'سيدي عمار (عنوان توضيحي)، عنابة', 'Sidi Amar (adresse illustrative), Annaba', 'Sidi Amar (illustrative address), Annaba',
     ['oil', 'filters']),
    ('w07', 'blida', 'Baraka Pro — ورشة البليدة', 'Baraka Pro — Atelier Blida', 'Baraka Pro — Blida Workshop',
     'أولاد يعيش (عنوان توضيحي)، البليدة', 'Ouled Yaïch (adresse illustrative), Blida', 'Ouled Yaich (illustrative address), Blida',
     ['oil', 'filters', 'diagnostics']),
    ('w08', 'bejaia', 'Baraka Pro — ورشة أقبو', 'Baraka Pro — Atelier Akbou', 'Baraka Pro — Akbou Workshop',
     'أقبو (عنوان توضيحي)، بجاية', 'Akbou (adresse illustrative), Béjaïa', 'Akbou (illustrative address), Bejaia',
     ['oil', 'maintenance']),
]

WORKSHOPS = {}
for _li, _lg in enumerate(LANGS):
    _rows = []
    for _row in _WORKSHOP_ROWS:
        _rows.append({
            'id': _row[0], 'wilaya': _row[1], 'name': _row[2 + _li],
            'address': _row[5 + _li], 'services': _row[8],
        })
    WORKSHOPS[_lg] = _rows

# ---------------------------------------------------------------------------
# UI messages consumed by main.js
# ---------------------------------------------------------------------------
_UI = {
    'ar': {
        'packAlt': 'عبوة توضيحية — {name}',
        'specsAria': 'مواصفات توضيحية',
        'prodTag': 'عبوة توضيحية',
        'details': 'عرض التفاصيل',
        'quote': 'طلب عرض سعر',
        'typeLine': None,
        'demoToast': '«{action}» — هذه الوجهة غير مفعّلة في النموذج الحالي.',
        'menuOpen': 'فتح قائمة التنقل',
        'menuClose': 'إغلاق قائمة التنقل',
        'form': {
            'required': 'هذا الحقل مطلوب.',
            'email': 'أدخل بريداً إلكترونياً صحيحاً.',
            'consent': 'يرجى الموافقة للمتابعة.',
            'sending': 'جارٍ الإرسال…',
            'send': 'إرسال الرسالة',
            'success': 'تم إرسال رسالتك بنجاح — سنعود إليك في أقرب وقت.',
            'successDemo': 'وضع تجريبي: تم التحقق من الحقول بنجاح، ولم يُرسَل أي شيء فعلياً. لتفعيل الإرسال، اربط النموذج عبر assets/js/config.js.',
            'error': 'تعذّر إرسال الرسالة. يرجى المحاولة مرة أخرى أو مراسلتنا مباشرة.',
            'invalid': 'يرجى تصحيح الحقول المحددة.',
            'prefillProduct': 'المنتج المطلوب: {name} ({id})',
            'prefillWorkshop': 'الورشة المختارة: {name} — {wilaya}',
        },
        'locator': {
            'all': 'كل الولايات',
            'wilaya': 'الولاية',
            'service': 'الخدمة',
            'allServices': 'كل الخدمات',
            'count': 'عرض {n} من أصل {total} ورشة توضيحية',
            'empty': 'لا توجد ورش تطابق هذا الاختيار في البيانات التوضيحية. جرّب تغيير الولاية أو الخدمة.',
            'book': 'اطلب موعداً',
            'demoTag': 'ورشة توضيحية',
            'services': {k: v[0] for k, v in SERVICES.items()},
            'wilayas': {k: v[0] for k, v in WILAYAS.items()},
        },
    },
    'fr': {
        'packAlt': 'Aperçu produit (démo) — {name}',
        'specsAria': 'Spécifications de démonstration',
        'prodTag': 'Aperçu démo',
        'details': 'Voir le détail',
        'quote': 'Demander un devis',
        'typeLine': None,
        'demoToast': '« {action} » — cette destination n\'est pas encore active dans cette démonstration.',
        'menuOpen': 'Ouvrir le menu de navigation',
        'menuClose': 'Fermer le menu de navigation',
        'form': {
            'required': 'Ce champ est obligatoire.',
            'email': 'Saisissez une adresse e-mail valide.',
            'consent': 'Merci de donner votre accord pour continuer.',
            'sending': 'Envoi en cours…',
            'send': 'Envoyer le message',
            'success': 'Votre message a bien été envoyé — nous reviendrons vers vous rapidement.',
            'successDemo': 'Mode démonstration : les champs ont été validés, mais rien n\'a réellement été envoyé. Pour activer l\'envoi, renseignez le formulaire via assets/js/config.js.',
            'error': 'L\'envoi du message a échoué. Merci de réessayer ou de nous contacter directement.',
            'invalid': 'Veuillez corriger les champs signalés.',
            'prefillProduct': 'Produit demandé : {name} ({id})',
            'prefillWorkshop': 'Atelier sélectionné : {name} — {wilaya}',
        },
        'locator': {
            'all': 'Toutes les wilayas',
            'wilaya': 'Wilaya',
            'service': 'Service',
            'allServices': 'Tous les services',
            'count': '{n} atelier(s) de démonstration sur {total}',
            'empty': 'Aucun atelier de démonstration ne correspond à cette sélection. Essayez une autre wilaya ou un autre service.',
            'book': 'Demander un rendez-vous',
            'demoTag': 'Atelier de démonstration',
            'services': {k: v[1] for k, v in SERVICES.items()},
            'wilayas': {k: v[1] for k, v in WILAYAS.items()},
        },
    },
    'en': {
        'packAlt': 'Demo packshot — {name}',
        'specsAria': 'Demo specifications',
        'prodTag': 'Demo preview',
        'details': 'View details',
        'quote': 'Request a quote',
        'typeLine': None,
        'demoToast': '“{action}” — this destination is not yet active in this demo.',
        'menuOpen': 'Open navigation menu',
        'menuClose': 'Close navigation menu',
        'form': {
            'required': 'This field is required.',
            'email': 'Enter a valid email address.',
            'consent': 'Please give your consent to continue.',
            'sending': 'Sending…',
            'send': 'Send message',
            'success': 'Your message has been sent — we will get back to you shortly.',
            'successDemo': 'Demo mode: the fields passed validation, but nothing was actually sent. To enable real submission, connect the form via assets/js/config.js.',
            'error': 'The message could not be sent. Please try again or contact us directly.',
            'invalid': 'Please correct the highlighted fields.',
            'prefillProduct': 'Product requested: {name} ({id})',
            'prefillWorkshop': 'Selected workshop: {name} — {wilaya}',
        },
        'locator': {
            'all': 'All wilayas',
            'wilaya': 'Wilaya',
            'service': 'Service',
            'allServices': 'All services',
            'count': 'Showing {n} of {total} demo workshops',
            'empty': 'No demo workshop matches this selection. Try another wilaya or service.',
            'book': 'Request an appointment',
            'demoTag': 'Demo workshop',
            'services': {k: v[2] for k, v in SERVICES.items()},
            'wilayas': {k: v[2] for k, v in WILAYAS.items()},
        },
    },
}


def i18n_payload(lang):
    return {
        'lang': lang,
        'ui': _UI[lang],
        'products': PRODUCTS[lang],
        'finder': FINDER[lang],
        'workshops': WORKSHOPS[lang],
    }
