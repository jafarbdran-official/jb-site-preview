#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Static preview of www.jafarbdran.com — same look, same words, real pages.

Every string here was read off the live site (2027-01-01) and is reproduced verbatim.
"""
import html, os, json

OUT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.jafarbdran.com"
TERMS = SITE + "/الشروط-والأحكام-وسياسة-الخصوصية"

NAV = [
    ("الرئيسية", "Home", "index.html", True),
    ("عن جعفر", "About", "about.html", True),
    ("الخدمات", "Services", "services.html", True),
    ("التغطيات واللقاءات", "Coverage and interviews", "coverage.html", True),
    ("الأخبار", "News", None, False),
    ("الحسابات", "Accounts", None, False),
    ("التقصي عن الحقائق", "Fact-checking", None, False),
    ("التوعية الرقمية", "Awareness", None, False),
    ("أدوات", "Tools", None, False),
    ("تواصل", "Contact", "contact.html", True),
    ("الشروط والأحكام", "Terms & Conditions", TERMS, True),
]

FOOT = [
    ("أبحاث الذكاء الاصطناعي", "AI research", None),
    ("التقصي عن الحقائق", "Fact-checking", None),
    ("أدوات", "Tools", None),
    ("تتبّع قضية", "Track a case", None),
    ("الحسابات الرسمية", "Official accounts", None),
    ("الشروط والأحكام", "Terms & Conditions", TERMS),
]



import re as _re
def calligraphy(variant="v1", cls="name-svg"):
    raw = open("assets/name-%s.svg" % variant, encoding="utf-8").read()
    raw = raw.replace("<svg ", '<svg class="%s" aria-hidden="true" focusable="false" ' % cls, 1)
    return raw

def bi(ar, en, tag="div", cls=""):
    c = ' class="%s"' % cls if cls else ""
    return '<%s%s lang="ar">%s</%s><%s%s lang="en">%s</%s>' % (tag, c, ar, tag, tag, c, en, tag)


def head(title_ar, title_en, desc_ar, desc_en, schema, page):
    return """<!DOCTYPE html>
<html lang="ar" dir="rtl" data-lang="ar" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{ta}</title>
<meta name="description" content="{da}">
<meta property="og:type" content="website">
<meta property="og:title" content="{ta}">
<meta property="og:description" content="{da}">
<meta property="og:site_name" content="جعفر بدران | Jafar Bdran">
<link rel="stylesheet" href="assets/style.css?v=10">
<script type="application/ld+json">{schema}</script>
</head>
<body data-page="{page}">""".format(ta=html.escape(title_ar), da=html.escape(desc_ar),
                                   schema=json.dumps(schema, ensure_ascii=False), page=page)


def header(cur):
    links = []
    for ar, en, href, built in NAV:
        if href is None:
            a = '<a href="#" data-soon="1">%s</a>' % bi(ar, en, "span")
        else:
            cls = ' class="cur"' if href == cur else ""
            a = '<a href="%s"%s>%s</a>' % (href, cls, bi(ar, en, "span"))
        links.append(a)
    return """
<header class="top"><div class="bar">
  <a class="brand" href="index.html">
    <span class="logo"><b>J</b><u></u><b>B</b></span>
    <span><strong>جعفر بدران</strong><small>JAFAR BDRAN</small></span>
  </a>
  <nav class="links">%s</nav>
  <div class="tools">
    <button class="iconb" id="langBtn" type="button" aria-label="اللغة / Language">EN</button>
    <button class="iconb" id="themeBtn" type="button" aria-label="الليل / النهار">◐</button>
    <a class="btn sos" href="contact.html">%s</a>
  </div>
</div></header>
""" % ("".join(links), bi("تقديم طلب عاجل", "Submit an urgent request", "span"))


def footer():
    cols = "".join('<a href="%s">%s</a>' % (h or "#", bi(a, e, "span")) for a, e, h in FOOT)
    return """
<footer><div class="wrap">
  <div class="cols">
    <div style="max-width:320px">
      <span class="logo" style="flex-direction:row;gap:8px"><b>J</b><u style="width:18px;margin:0 4px"></u><b>B</b></span>
      %s
    </div>
    <div style="display:grid;gap:8px">%s</div>
  </div>
  <div class="cr">%s</div>
</div></footer>
<script src="assets/app.js?v=6"></script>
</body></html>
""" % (bi("جعفر بدران — الموقع الرسمي", "Jafar Bdran — official website", "div"),
       cols, bi("© جعفر بدران. جميع الحقوق محفوظة.", "© Jafar Bdran. All rights reserved.", "span"))


def page(title_ar, title_en, desc_ar, desc_en, schema, cur, body):
    return (head(title_ar, title_en, desc_ar, desc_en, schema, cur) + header(cur) + body + footer())


# ---------------------------------------------------------------- home
STATS = [
    ("+9", "سنوات من الخبرة العملية والبحثية", "+9", "Years of hands-on and research experience"),
    ("١٠٠٪", "سرّية تامة في التعامل مع كل قضية", "100%", "Complete confidentiality in every case"),
    ("+6", "منصات وشركات عالمية، أعمال وأنشطة مهنية عبر قنواتها الرسمية", "+6",
     "Global platforms and companies, professional work and activities through their official channels"),
]
OUTLETS = ["سيريا ون", "ارتا اف ام", "أنا سوريا", "NDTV", "وكالة سانا", "عنب بلدي", "دار مو نيوز", "eSyria", "نبض", "سبوتنيك"]
OUTLETS_EN = ["Syria One TV", "ارتا اف ام", "أنا سوريا", "NDTV", "SANA", "Enab Baladi", "Dar Mo News", "eSyria", "Nabd", "Sputnik"]

PILLARS = [
    ("أ", "A", "الحماية والاستجابة", "Protection and response",
     ["استعادة الحسابات المخترقة", "مكافحة الابتزاز الإلكتروني", "تأمين الحسابات الرسمية"],
     ["Recovering hacked accounts", "Fighting online blackmail", "Securing official accounts"]),
    ("ب", "B", "الإعلام الرقمي", "Digital media",
     ["التوثيق والتحقق", "خدمات المنصات العالمية وحسابات الشركات والشخصيات", "الإدارة الرقمية للشخصيات"],
     ["Verification and fact-checking", "Global platform services and accounts for companies and public figures",
      "Digital management for public figures"]),
    ("ج", "C", "البحث والتوعية", "Research and awareness",
     ["حوكمة الذكاء الاصطناعي المحلي", "التوعية بالأمن الرقمي", "الأخبار والمقالات التقنية"],
     ["Local AI governance", "Digital security awareness", "Tech news and articles"]),
]

NEWS = [
    ("تسريبات البيانات", "2027-01-01",
     "مليون ومئة ألف في سنغافورة: اختراق نظام علاقات عملاء صحي، ثم اتساع البيانات المكشوفة بعد ستة أيام",
     "أعلنت «إن إتش جي هيلث» و«سينابكس»، الجهة التقنية التابعة لوزارة الصحة السنغافورية، في 24 كانون الأول أن وصولاً غير مصرح به جرى إلى نظام إدارة علاقات العملاء في المجموعة الصحية، وأن البيانات الشخصية لنحو مليون ومئة ألف شخص تعرّضت للوصول، تشمل الأسماء وبيانات الاتصال وأرقام الهوية"),
    ("أمن الشركات", "2027-01-01",
     "بيانات الرواتب والحسابات البنكية: اختراق نظام داخلي في كوريا يبدأ بحساب دخول لا ببرمجية خبيثة",
     "أعلنت «كنتاكي كوريا» في 31 كانون الأول أن طرفاً خارجياً استخدم بيانات حساب دخول للوصول غير المصرح به إلى نظام العمل الجماعي في الشركة بين 26 و28 كانون الأول، وأنه نزّل مجموعة من الملفات، وأن بعضها يحتوي بيانات شخصية لموظفين حاليين وسابقين ولممثلي شركات شريكة."),
    ("تسريبات البيانات", "2027-01-01",
     "سبعة آلاف يورو خرجت من محفظة رقمية: اختراق مؤسسة مدفوعات يونانية يبدأ من نظام المعاملات لا من البطاقات",
     "أعلنت «تيليكوم بايمنتس»، مؤسسة النقود الإلكترونية التابعة لمجموعة «أو تي إي» اليونانية والمرخّصة من بنك اليونان، في 30 كانون الأول أن وصولاً غير مصرح به حدث إلى أحد أنظمتها في 24 كانون الأول نتيجة «فعل خبيث من أطراف ثالثة»، وأنه أتاح الوصول إلى عدد محدود من البيانات الشخصية."),
]

PRESS = [
    ("تلفزيون الخبر", "Alkhabar TV", "سوريا ترخص لـ\"ستارلينك\" لتقديم الإنترنت الفضائي.. خبير يشرح",
     "Syria licenses Starlink to provide satellite internet, an expert explains"),
    ("آرتا دمشق", "Arta Damascus", "جعفر بدران لـ آرتا دمشق: «ستارلينك» في سوريا.. كفاءة الخدمة وجودتها وهل تكون بديلاً للإنترنت التقليدي",
     "Jafar Bdran to Arta Damascus: Starlink in Syria, how good the service is and whether it can replace traditional internet"),
    ("سيريا ون", "Syria One TV", "جعفر بدران لـ Syria One: «تشات جي بي تي» طبيباً في سوريا.. «الهلوسة التقنية» قد تحوّل الاستشارة المجانية إلى خطر صحي",
     "Jafar Bdran to Syria One: ChatGPT as a doctor in Syria, 'technical hallucination' can turn free advice into a health risk"),
    ("ارتا اف ام", "ارتا اف ام", "خبير أمن المعلومات جعفر بدران يوضح: ارتفاع سرعات الإنترنت لم يكن اختراقاً بل توقف أنظمة الرصيد والباقات",
     "خبير أمن المعلومات جعفر بدران يوضح: ارتفاع سرعات الإنترنت لم يكن اختراقاً بل توقف أنظمة الرصيد والباقات"),
]

PARTNERS = ["Meta", "TikTok", "X", "YouTube", "Google", "Wikipedia"]

REQ_CARDS = [
    ("طلب عاجل / استجابة سريعة", "Urgent / rapid-response request",
     "للحالات التي تمسّ أمن حسابك ولا تحتمل التأخير.", "For matters that put your account security at risk and cannot wait."),
    ("التواصل الإعلامي", "Media inquiry", "مقابلة أو تصريح أو تغطية أو شراكة.",
     "An interview, statement, coverage or partnership."),
    ("طلب خدمة أو استشارة", "Service or consultation request", "لكل ما لا يستدعي استجابة فورية.",
     "For anything that does not need an immediate response."),
]

ACCOUNTS = [
    ("الصفحة الرسمية", "Official page", "Facebook", "jafarbadran4", "https://facebook.com/jafarbadran4"),
    ("الحساب الرسمي", "Official account", "Instagram", "@jafar_bdran", "https://instagram.com/jafar_bdran"),
    ("الحساب الرسمي", "Official account", "X", "@Jafarbdran3", "https://x.com/Jafarbdran3"),
    ("القناة الرسمية للتحديثات", "Official updates channel", "Telegram", "@jafarbdran", "https://t.me/jafarbdran"),
]


def home_body():
    stats = "".join(
        '<div class="stat"><b>%s</b>%s</div>' % (ar_n, bi(ar_t, en_t, "span")) for ar_n, ar_t, en_n, en_t in STATS)
    strip = "".join("<span>%s</span>" % o for o in OUTLETS)
    strip_en = "".join("<span>%s</span>" % o for o in OUTLETS_EN)
    pillars = ""
    for ltr_ar, ltr_en, t_ar, t_en, items_ar, items_en in PILLARS:
        lis = "".join("<li>%s</li>" % i for i in items_ar)
        lis_en = "".join("<li>%s</li>" % i for i in items_en)
        pillars += """<div class="pillar"><div class="ltr">%s</div><div>
          <h3 style="margin:0">%s</h3>
          <ul lang="ar">%s</ul><ul lang="en">%s</ul>
        </div></div>""" % (ltr_ar, bi(t_ar, t_en, "span"), lis, lis_en)
    news = ""
    for cat, date, title, exc in NEWS:
        news += """<article class="post"><div class="meta">%s · %s</div><h3>%s</h3>
          <div style="font-size:12px;color:var(--mut);margin-bottom:8px">%s</div>
          <p>%s</p></article>""" % (cat, date, title, bi("جعفر بدران", "Jafar Bdran", "span"), exc)
    press = ""
    for out_ar, out_en, hl_ar, hl_en in PRESS:
        press += '<a href="#"><span class="out">%s</span><span class="hl">%s</span></a>' % (
            bi(out_ar, out_en, "span"), bi(hl_ar, hl_en, "span"))
    partners = "".join("<span>%s</span>" % p for p in PARTNERS)
    req = "".join('<div class="card"><h3>%s</h3><p>%s</p></div>' % (bi(a, e, "span"), bi(b, f, "span"))
                  for a, e, b, f in REQ_CARDS)
    accounts = "".join(
        '<a class="card" href="%s" target="_blank" rel="noopener"><div style="font-size:12px;color:var(--acc)">%s</div>'
        '<h3 style="margin:6px 0 2px">%s</h3><p>%s</p></a>' % (url, bi(k_ar, k_en, "span"), p, h)
        for k_ar, k_en, p, h, url in ACCOUNTS)

    return """
<div class="hero2">
  <div class="photo"></div>
  <div class="wrap"><div class="inner">
    <div class="eyebrow">%s</div>
    <h1 class="name"><span lang="ar">%s</span><span lang="en">%s</span></h1>
    <div class="latin">Jafar Bdran</div>
    <p class="lead">%s</p>
    <div class="cta">
      <a class="btn pri" href="contact.html">%s</a>
      <a class="btn" href="contact.html">%s</a>
      <a class="btn" href="about.html">%s</a>
    </div>
    <div class="chips"><span>%s</span><span>%s</span><span>%s</span><span>%s</span></div>
  </div></div>
</div>

<section><div class="wrap">
  <div class="stats">%s</div>
  <div style="margin-top:26px;display:flex;align-items:center;gap:18px;flex-wrap:wrap">
    <div><b style="font-size:34px;color:var(--acc);font-family:Amiri,serif">0</b>
      <span style="color:var(--mut)">%s</span></div>
    <button class="btn" type="button">%s ▾</button>
  </div>
</div></section>

<div class="strip"><div class="wrap"><div style="font-size:12px;color:var(--acc);padding-top:14px">%s</div>
  <div class="row"><span lang="ar">%s</span><span lang="en">%s</span></div>
</div></div>

<section><div class="wrap">
  <div class="eyebrow">%s</div>
  <h2 class="sec">%s</h2>
  <p class="sub">%s</p>
  %s
  <div style="margin-top:26px"><a class="btn" href="about.html">%s</a></div>
</div></section>

<section><div class="wrap">
  <div class="eyebrow">%s</div>
  <h2 class="sec">%s</h2>
  <p class="sub">%s</p>
  <div class="grid g3">%s</div>
  <div style="margin-top:26px"><a class="btn" href="#">%s</a></div>
</div></section>

<section><div class="wrap">
  <div class="eyebrow">%s</div>
  <h2 class="sec">%s</h2>
  <p class="sub">%s</p>
  <div class="press">%s</div>
  <div style="margin-top:26px"><a class="btn" href="coverage.html">%s</a></div>
</div></section>

<div class="strip"><div class="wrap"><div style="font-size:12px;color:var(--acc);padding-top:14px">%s</div>
  <p class="sub" style="margin:6px 0 0">%s</p>
  <div class="row">%s</div>
</div></div>

<section><div class="wrap">
  <div class="eyebrow">%s</div>
  <h2 class="sec">%s</h2>
  <p class="sub">%s</p>
  <div class="grid g3" style="margin-bottom:26px">
    <div class="card"><h3>١</h3><p>%s</p></div>
    <div class="card"><h3>٢</h3><p>%s</p></div>
    <div class="card"><h3>٣</h3><p>%s</p></div>
  </div>
  <div class="grid g3">%s</div>
  <div style="margin-top:26px"><a class="btn" href="#">%s</a></div>
</div></section>

<section><div class="wrap">
  <h2 class="sec">%s</h2>
  <p class="sub">%s</p>
  <div class="grid g3">
    <div class="card"><h3>▶</h3><p>%s</p></div>
    <div class="card"><h3>▶</h3><p>%s</p></div>
    <div class="card"><h3>▶</h3><p>%s</p></div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="eyebrow">%s</div>
  <h2 class="sec">%s</h2>
  <p class="sub">%s</p>
  <div class="grid g2">%s</div>
  <div style="margin-top:26px"><a class="btn" href="#">%s</a></div>
</div></section>

<section><div class="wrap">
  <div class="eyebrow">%s</div>
  <h2 class="sec">%s</h2>
  <p class="sub">%s</p>
  <div class="cta"><a class="btn pri" href="contact.html">%s</a><a class="btn" href="#">%s</a></div>
</div></section>
""" % (
        bi("الموقع الرسمي", "Official website", "span"),
        calligraphy("v1"), "جعفر بدران",
        bi("جعفر بدران، خبير في الأمن الرقمي ووسائل التواصل الاجتماعي، ومؤثر في المجال التقني.",
           "Jafar Bdran is a security and social media expert and a tech influencer.", "span"),
        bi("تقديم طلب عاجل", "Submit an urgent request", "span"),
        bi("كل نماذج الطلبات", "All request forms", "span"),
        bi("تعرّف على جعفر", "Get to know Jafar", "span"),
        bi("الأمن الرقمي", "Digital security", "span"), bi("الإعلام", "Media", "span"),
        bi("البحث", "Research", "span"), bi("الذكاء الاصطناعي", "Artificial intelligence", "span"),
        stats,
        bi("قضايا عام 2027", "Cases in 2027", "span"),
        bi("القضايا حسب السنة", "Cases by year", "span"),
        bi("حضور موثّق في وسائل الإعلام", "Documented coverage in the media", "span"),
        strip, strip_en,
        bi("من هو", "Who he is", "span"),
        "جعفر بدران",
        bi("ميادين عمله.", "The areas he works in.", "span"),
        pillars,
        bi("المزيد عني", "More about me", "span"),
        bi("مجالات العمل", "Fields of work", "span"),
        bi("الأخبار", "News", "span"),
        bi("آخر الأخبار والمقالات", "Latest news and articles", "span"),
        news,
        bi("كل الأخبار والمقالات", "All news and articles", "span"),
        bi("حضور", "Appearances", "span"),
        bi("الإعلام", "Media", "span"),
        bi("لقاءات وتغطيات موثّقة، وبيانات رسمية عند صدورها.",
           "Documented interviews and coverage, with official statements as they are issued.", "span"),
        press,
        bi("كل اللقاءات والتغطيات", "All interviews and coverage", "span"),
        bi("شراكات", "Partnerships", "span"),
        bi("شراكات وأعمال وأنشطة مع عدد من الشركات والمنصات",
           "Partnerships, work and activities with a number of companies and platforms", "span"),
        partners,
        bi("الطلبات", "Requests", "span"),
        bi("كيف يمكنني مساعدتك؟", "How can I help you?", "span"),
        bi("ثلاثة مسارات واضحة. يُسجَّل كل طلب برقم قضية تتابع به حالته بنفسك، وبسرّية تامة.",
           "Three clear paths. Every request is logged under a case number you can follow yourself, in full confidence.", "span"),
        bi("تعبئة نموذج قصير", "Fill in a short form", "span"),
        bi("استلام رقم القضية", "Receive your case number", "span"),
        bi("متابعة الحالة", "Follow the status", "span"),
        req,
        bi("تتبّع قضيتك", "Track your case", "span"),
        bi("شكر وتقدير", "Thanks &amp; Appreciation", "span"),
        bi("منشورات وفيديوهات شاركها أشخاص وصفحات شكراً وتقديراً.",
           "Posts and videos shared by people and pages in thanks and appreciation.", "span"),
        bi("فيديو استعادة الصفحة", "فيديو استعادة الصفحة", "span"),
        bi("صفحة ليندا بيطار على فيسبوك ↗", "صفحة ليندا بيطار على فيسبوك ↗", "span"),
        bi("شاهد المنشور ↗", "شاهد المنشور ↗", "span"),
        bi("الرسمية", "Official", "span"),
        bi("الحسابات والمواقع الرسمية", "Official sites and accounts", "span"),
        bi("القنوات الوحيدة المعتمدة باسمي.", "The only channels approved in my name.", "span"),
        accounts,
        bi("كل الحسابات", "All accounts", "span"),
        bi("تواصل", "Contact", "span"),
        bi("للتواصل والطلبات", "Contact and requests", "span"),
        bi("الطلبات تُقدَّم عبر النموذج الرسمي فقط.", "Requests are submitted through the official form only.", "span"),
        bi("تقديم طلب", "Submit a request", "span"),
        bi("الحسابات الرسمية", "Official accounts", "span"),
    )


# ---------------------------------------------------------------- about
ABOUT_P1_AR = "جعفر بدران باحث أمني وصحفي متخصص في أمن المعلومات والإعلام الرقمي، ينشط في مجال التكنولوجيا والأمن الرقمي منذ عام 2015."
ABOUT_P1_EN = "Jafar Bdran is a security researcher and journalist specializing in information security and digital media, active in technology and digital security since 2015."
ABOUT_P2_AR = "متخصص في إدارة وتأمين الحسابات والمنصات الرقمية وحماية خصوصية الأفراد و الشخصيات العامة والمؤسسات. حاصل على إجازة في الحقوق من الجامعة الافتراضية السورية وشهادات متخصصة في أمن المعلومات والتسويق الرقمي"
ABOUT_P2_EN = "Specialized in managing and securing digital accounts and platforms and protecting the privacy of individuals, public figures and institutions. Holds a law degree from the Syrian Virtual University and specialized certificates in information security and digital marketing"


def about_body():
    return """
<section style="padding-top:56px"><div class="wrap">
  <div style="max-width:820px">
  <div class="eyebrow">%s</div>
  <h1 class="sec" style="font-size:clamp(30px,4vw,44px)">%s</h1>
  <p class="lead" style="font-size:18px;color:var(--acc)">%s</p>
  <p style="max-width:760px;font-size:16px">%s</p>
  <p style="max-width:760px;font-size:16px">%s</p>
  <div class="chips" style="max-width:none">
    <span>%s</span><span>%s</span><span>%s</span>
  </div>
  <div class="cta" style="margin-top:26px">
    <a class="btn pri" href="contact.html">%s</a>
    <a class="btn" href="index.html">%s</a>
  </div>
  <div class="card" style="margin-top:34px;max-width:520px">
    <div style="font-size:12px;color:var(--acc)">%s</div>
    <h3 style="margin:6px 0 0">%s</h3>
  </div>
</div>
</div></section>
""" % (
        bi("عن جعفر", "About", "span"),
        bi("عن جعفر بدران", "About Jafar Bdran", "span"),
        bi("باحث أمني وصحفي.", "Security researcher and journalist.", "span"),
        bi(ABOUT_P1_AR, ABOUT_P1_EN, "span"),
        bi(ABOUT_P2_AR, ABOUT_P2_EN, "span"),
        bi("أمن سيبراني", "Cybersecurity", "span"),
        bi("ذكاء اصطناعي", "Artificial intelligence", "span"),
        bi("إعلام رقمي", "Digital media", "span"),
        bi("تواصل معي", "Contact me", "span"),
        bi("الحسابات الرسمية", "Official accounts", "span"),
        bi("عضو في", "Member of", "span"),
        bi("الاتحاد الدولي للصحفيين (IFJ)", "International Federation of Journalists (IFJ)", "span"),
    )


# ---------------------------------------------------------------- services
SERVICES = [
    ("أمن المعلومات والأمن السيبراني والتحقيق الرقمي", "Cybersecurity &amp; InfoSec Operations",
     "تأمين الحسابات والمواقع والأنظمة، فحص الثغرات الأمنية، استرجاع الحسابات المخترقة، وتقديم خطط حماية استباقية وتحقيقات جنائية رقمية.",
     "Complete account and system defense, vulnerability assessment, breach recovery, and digital forensics."),
    ("إدارة وتأمين وسائل التواصل الاجتماعي", "Social Media Management &amp; Shielding",
     "إدارة الحسابات الرسمية والشخصية للشركات والمؤثرين، تحسين الهوية الرقمية، وضع استراتيجيات النشر والحماية من الانتحال.",
     "Executive profile management, brand identity optimization, content schedule, and impersonation defense."),
    ("التسويق الرقمي وبناء وتوثيق السمعة", "Digital Strategy &amp; Reputation Building",
     "إعداد وتنفيذ الحملات الإعلانية الممولة، تحسين محركات البحث (SEO)، إدارة السمعة الرقمية، وإعداد ملفات التوثيق المعتمدة.",
     "Sponsored marketing campaigns, advanced search optimization, and executive verification dossier preparation."),
    ("حلول منصات التواصل وتوثيق الحسابات", "Social Platform Solutions &amp; Account Verification",
     "حل المشاكل المعقدة في منصات التواصل الاجتماعي، المساعدة في توثيق الحسابات الرسمية، استرجاع الحسابات المقيدة، وإدارة الحسابات الإعلانية والحملات.",
     "Resolving complex social platform issues, official account verification assistance, restricted account recovery, and ad account and campaign management."),
    ("مكافحة الابتزاز والجرائم الإلكترونية وسرية البيانات", "Anti-Cyber Extortion &amp; Incident Containment",
     "التعامل مع حالات الابتزاز الإلكتروني بسرية مطلقة، تحييد التهديدات الرقمية، وتقديم الإرشادات النفسية والتقنية والقانونية.",
     "Discreet handling of blackmail, digital threat mitigation, and complete technical and legal containment."),
    ("حماية الملكية الفكرية وصناعة المحتوى الرقمي", "IP Protection &amp; Digital Copyright Enforcement",
     "حماية حقوق النشر الرقمية، إزالة المحتوى المسروق والانتحال، كتابة المقالات التقنية، وصناعة المحتوى المرئي والأدلة.",
     "Takedown of pirated content and fake profiles, IP enforcement, and professional technical content writing."),
    ("الذكاء الاصطناعي والأتمتة والحلول المحلية (Local AI)", "AI Engineering &amp; Privacy-First On-Prem LLMs",
     "بناء وتشغيل نماذج الذكاء الاصطناعي محلياً بدون إنترنت، أتمتة المهام اليومية، وتطوير الأنظمة الذكية المستقلة والآمنة.",
     "On-premise offline LLM deployment, workflow automation, and custom autonomous intelligent agent design."),
    ("الاستشارات التقنية والتقاضي والتحليل الجنائي", "Digital Forensics &amp; Legal Expert Testimony",
     "تقديم استشارات فنية للقضايا القانونية، إعداد تقارير جنائية رقمية معتمدة، وتقديم الدعم في جرائم تقنية المعلومات.",
     "Forensic artifact analysis, verified technical expert witness reports, and IT cybercrime support."),
    ("التطوير البرمجي والتدريب وورش العمل التخصصية", "Software Engineering &amp; Professional Workshops",
     "تطوير بوتات وأنظمة أتمتة، تدريب الأفراد والفرق على أمن المعلومات والأمن الرقمي والذكاء الاصطناعي.",
     "Custom automation bot engineering, specialized cybersecurity training, and local AI mastery workshops."),
]


def services_body():
    rows = ""
    for i, (t_ar, t_en, d_ar, d_en) in enumerate(SERVICES, 1):
        rows += """<div class="svc"><div class="num">%02d</div><div>
          <h3>%s</h3><p>%s</p>
          <a href="contact.html">%s</a></div></div>""" % (
            i, bi(t_ar, t_en, "span"), bi(d_ar, d_en, "span"),
            bi("اطلب هذه الخدمة", "Request this service", "span"))
    return """
<section style="padding-top:56px"><div class="wrap">
  <div class="eyebrow">%s</div>
  <h1 class="sec" style="font-size:clamp(30px,4vw,44px)">%s</h1>
  <p class="sub">%s</p>
  %s
</div></section>
""" % (bi("الخدمات", "Services", "span"),
       bi("مجالات العمل والخدمات", "Fields of work and services", "span"),
       bi("تسعة مجالات متخصصة. كل خدمة تفتح لك نموذج طلب جاهز.",
          "Nine specialized fields. Each service opens a ready-made request form.", "span"),
       rows)


# ---------------------------------------------------------------- coverage
COVERAGE = [
    ("تلفزيون الخبر", "Alkhabar TV", "سوريا ترخص لـ\"ستارلينك\" لتقديم الإنترنت الفضائي.. خبير يشرح",
     "Syria licenses Starlink to provide satellite internet, an expert explains"),
    ("آرتا دمشق", "Arta Damascus", "جعفر بدران لـ آرتا دمشق: «ستارلينك» في سوريا.. كفاءة الخدمة وجودتها وهل تكون بديلاً للإنترنت التقليدي",
     "Jafar Bdran to Arta Damascus: Starlink in Syria, how good the service is and whether it can replace traditional internet"),
    ("سيريا ون", "Syria One TV", "جعفر بدران لـ Syria One: «تشات جي بي تي» طبيباً في سوريا.. «الهلوسة التقنية» قد تحوّل الاستشارة المجانية إلى خطر صحي",
     "Jafar Bdran to Syria One: ChatGPT as a doctor in Syria, 'technical hallucination' can turn free advice into a health risk"),
    ("ارتا اف ام", "ارتا اف ام", "خبير أمن المعلومات جعفر بدران يوضح: ارتفاع سرعات الإنترنت لم يكن اختراقاً بل توقف أنظمة الرصيد والباقات",
     "خبير أمن المعلومات جعفر بدران يوضح: ارتفاع سرعات الإنترنت لم يكن اختراقاً بل توقف أنظمة الرصيد والباقات"),
    ("أنا سوريا", "أنا سوريا", "لقاء مع جعفر بدران: الذكاء الاصطناعي.. بين ثورة الاتصالات ومستقبل الإنسان",
     "لقاء مع جعفر بدران: الذكاء الاصطناعي.. بين ثورة الاتصالات ومستقبل الإنسان"),
    ("NDTV", "NDTV", "انتشار عالمي لتصميمات بالذكاء الاصطناعي من إبداع جعفر بدران: هكذا يرى الذكاء الاصطناعي الأدوار الوظيفية",
     "انتشار عالمي لتصميمات بالذكاء الاصطناعي من إبداع جعفر بدران: هكذا يرى الذكاء الاصطناعي الأدوار الوظيفية"),
    ("وكالة سانا للأنباء", "SANA News Agency", "تغطية وكالة الأنباء السورية سانا (SANA) حول النشاط التقني والأمني لـ جعفر بدران",
     "Syrian Arab News Agency (SANA) coverage of Jafar Bdran's tech and security activity"),
    ("عنب بلدي", "Enab Baladi", "تطبيقات للهاتف الذكي تساعدك في حالات الطوارئ الرقمية والسلامة",
     "Smartphone apps that help you in digital emergencies and safety"),
    ("مدونة وطن", "Watan Blog (eSyria)", "جعفر بدران.. خبير أمني بشهادة شركات عملاقة وتجارب ميدانية",
     "Jafar Bdran: a security expert endorsed by tech giants and field experience"),
    ("موقع دارمو الإخباري", "Darmo News", "خبير ذكاء صناعي يوضح لـ \"دارمو\" حقيقة تطورات النماذج التوليدية",
     "AI expert explains to Darmo the reality of generative model developments"),
    ("منصة نبض الإخبارية", "Nabd News Platform", "جعفر بدران: الذكاء الاصطناعي أصبح يدخل في جميع التخصصات والمجالات",
     "Jafar Bdran: AI now enters all specialties and fields"),
    ("تلفزيون الخبر", "Alkhabar TV", "تغطية تلفزيون الخبر حول الأمن الرقمي وحماية الحسابات الشخصية",
     "Alkhabar TV coverage on digital security and protecting personal accounts"),
    ("سبوتنيك عربي", "Sputnik Arabic", "تحليل ظواهر المنصات الرقمية ومخاطر التطبيقات على سلامة المستخدمين",
     "Analysis of digital platform phenomena and app risks to user safety"),
    ("ترندينغ سوريا", "Trending Syria", "تحذير أمني عاجل من رسائل واتساب الاحتيالية واختراق الحسابات",
     "Urgent security warning about scam WhatsApp messages and account hacks"),
    ("أثر برس", "Athr Press", "اتصالات الواتساب من أرقام خارجية مشبوهة: تحذيرات وتدابير الحماية الفورية",
     "WhatsApp calls from suspicious foreign numbers: warnings and immediate protection measures"),
    ("يلا نيوز", "Yalla News", "تحذيرات من اتصالات واتساب مشبوهة تستهدف المستخدمين: احتيال وسرقة بيانات",
     "Warnings about suspicious WhatsApp calls targeting users: fraud and data theft"),
    ("تفاصيل برس", "Tafaseel Press", "تغطية تفاصيل برس حول الجرائم الإلكترونية وإجراءات التوعية المجتمعية",
     "Tafaseel Press coverage of cybercrime and community awareness measures"),
]


def coverage_body():
    rows = "".join('<a href="#"><span class="out">%s</span><span class="hl">%s</span></a>' % (
        bi(o_ar, o_en, "span"), bi(h_ar, h_en, "span")) for o_ar, o_en, h_ar, h_en in COVERAGE)
    return """
<section style="padding-top:56px"><div class="wrap">
  <div class="eyebrow">%s</div>
  <h1 class="sec" style="font-size:clamp(30px,4vw,44px)">%s</h1>
  <p class="sub">%s</p>
  <div class="tabs">
    <button class="on" type="button">%s</button>
    <button type="button">%s</button>
  </div>
  <div class="press">%s</div>
</div></section>
""" % (bi("حضور", "Appearances", "span"), bi("الإعلام", "Media", "span"),
       bi("اللقاءات والتغطيات الموثّقة بروابطها الأصلية، والبيانات الرسمية.",
          "Documented interviews and coverage with their original links, and official statements.", "span"),
       bi("التغطيات واللقاءات", "Coverage and interviews", "span"),
       bi("البيانات الرسمية", "Official statements", "span"),
       rows)


# ---------------------------------------------------------------- contact
def contact_body():
    svc_opts = "".join("<option>%s</option>" % t[0] for t in SERVICES)
    svc_opts_en = "".join("<option>%s</option>" % t[1] for t in SERVICES)
    types_ar = ["اختراق حساب", "ابتزاز إلكتروني", "انتحال هوية", "تقييد أو إيقاف حساب", "أخرى"]
    types_en = ["Account hack", "Online blackmail", "Impersonation", "Account restriction or suspension", "Other"]
    return """
<section style="padding-top:56px"><div class="wrap">
  <div class="eyebrow">%s</div>
  <h1 class="sec" style="font-size:clamp(30px,4vw,44px)">%s</h1>
  <p class="sub">%s</p>
  <p class="sub">%s</p>

  <div class="note" style="margin-bottom:26px">
    <strong>%s</strong>
    <ul>
      <li>%s</li><li>%s</li><li>%s</li>
    </ul>
  </div>

  <div class="note" style="margin-bottom:26px">
    <strong>%s</strong>
    <div style="margin-top:8px">%s</div>
    <div style="margin-top:6px"><a href="mailto:cases@jafarbdran.com" style="color:var(--acc)">cases@jafarbdran.com</a>
      · <a href="mailto:support@jafarbdran.com" style="color:var(--acc)">support@jafarbdran.com</a></div>
  </div>

  <div class="tabs">
    <button class="on" type="button">%s</button>
    <button type="button">%s</button>
  </div>

  <form id="reqForm" style="max-width:720px" onsubmit="return previewSubmit(event)">
    <div class="field"><label>%s</label><input required></div>
    <div class="field"><label>%s</label><input type="email" required></div>
    <div class="field"><label>%s</label><input></div>
    <div class="field"><label>%s</label>
      <select><option lang="ar">—</option><optgroup label="AR" lang="ar">%s</optgroup></select>
      <select lang="en" style="margin-top:8px"><option>—</option>%s</select>
    </div>
    <div class="field"><label>%s</label>
      <select lang="ar"><option>—</option>%s</select>
      <select lang="en" style="margin-top:8px"><option>—</option>%s</select>
    </div>
    <div class="field"><label>%s</label><input></div>
    <div class="field"><label>%s</label><input></div>
    <div class="field"><label>%s</label><textarea rows="5"></textarea></div>
    <button class="btn pri" type="submit">%s</button>
    <p class="sub" style="margin-top:14px">%s</p>
    <div id="formMsg" style="display:none" class="note"></div>
  </form>
</div></section>
""" % (
        bi("الطلبات", "Requests", "span"),
        bi("تقديم طلب", "Submit a request", "span"),
        bi("كل طلب يتحول تلقائياً إلى قضية برقم خاص (JB-CASE) تتابعها بنفسك.",
           "Every request automatically becomes a case with its own ID (JB-CASE) that you track yourself.", "span"),
        bi("بإرسال هذا الطلب، فإنك تقرّ وتوافق على الشروط والأحكام و سياسة الخصوصية.",
           "By submitting this request, you acknowledge and agree to the Terms &amp; Conditions and the Privacy Policy.", "span"),
        bi("قبل أن ترسل", "Before you send", "span"),
        bi("بياناتك لا يراها إلا الفريق المختص.", "Only the specialized team sees your data.", "span"),
        bi("ملاحظات الفريق الداخلية لا تُعرض لأحد.", "Internal team notes are never shown to anyone.", "span"),
        bi("لا نطلب كلمات المرور في هذا النموذج أبداً.", "We never ask for passwords in this form.", "span"),
        bi("العناوين الرسمية للبريد الإلكتروني", "Official email addresses", "span"),
        bi("قد يصلك بريد إلكتروني بخصوص طلبك من العناوين الرسمية التالية:",
           "You may receive an email about your request from the following official addresses:", "span"),
        bi("استشارة وخدمة", "Consultation and service", "span"),
        bi("إعلام وشراكات", "Media and partnerships", "span"),
        bi("الاسم الكامل", "Full name", "span"),
        bi("البريد الإلكتروني", "Email", "span"),
        bi("الهاتف أو واتساب (اختياري)", "Phone or WhatsApp (optional)", "span"),
        bi("الخدمة المطلوبة", "Requested service", "span"), svc_opts, svc_opts_en,
        bi("نوع الحالة", "Case type", "span"),
        "".join("<option>%s</option>" % t for t in types_ar),
        "".join("<option>%s</option>" % t for t in types_en),
        bi("المنصة (فيسبوك، إنستغرام...)", "Platform (Facebook, Instagram...)", "span"),
        bi("رابط الحساب أو الصفحة المعنية (اختياري)", "Link to the account or page (optional)", "span"),
        bi("وصف الحالة", "Case description", "span"),
        bi("إرسال الطلب", "Send request", "span"),
        bi("بإرسالك الطلب توافق على معالجة بياناتك لغرض المتابعة فقط.",
           "By sending the request you agree to your data being processed for follow-up only.", "span"),
    )


SCHEMA_PERSON = {
    "@context": "https://schema.org", "@type": "Person", "name": "جعفر بدران",
    "alternateName": "Jafar Bdran", "url": SITE,
    "jobTitle": "باحث أمني وصحفي",
    "knowsAbout": ["أمن المعلومات", "الأمن السيبراني", "الإعلام الرقمي", "الذكاء الاصطناعي"],
    "sameAs": ["https://facebook.com/jafarbadran4", "https://instagram.com/jafar_bdran",
               "https://x.com/Jafarbdran3", "https://t.me/jafarbdran"],
}
SCHEMA_SERVICE = {
    "@context": "https://schema.org", "@type": "ItemList",
    "name": "مجالات العمل والخدمات",
    "itemListElement": [{"@type": "Service", "name": s[0], "description": s[2], "provider": {"@type": "Person", "name": "جعفر بدران"}}
                        for s in SERVICES],
}
SCHEMA_CONTACT = {
    "@context": "https://schema.org", "@type": "ContactPage", "name": "تقديم طلب",
    "url": SITE + "/contact",
    "mainEntity": {"@type": "Person", "name": "جعفر بدران",
                   "email": "cases@jafarbdran.com"},
}
SCHEMA_HOME = {
    "@context": "https://schema.org", "@type": "WebSite", "name": "جعفر بدران | Jafar Bdran",
    "url": SITE, "inLanguage": ["ar", "en"],
    "publisher": {"@type": "Person", "name": "جعفر بدران"},
}
SCHEMA_ABOUT = {"@context": "https://schema.org", "@type": "AboutPage", "name": "عن جعفر بدران",
                "url": SITE + "/about", "mainEntity": SCHEMA_PERSON}
SCHEMA_COVERAGE = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "التغطيات واللقاءات",
                   "url": SITE + "/coverage"}

PAGES = [
    ("index.html", "جعفر بدران | Jafar Bdran", "Home",
     "جعفر بدران، خبير في الأمن الرقمي ووسائل التواصل الاجتماعي، ومؤثر في المجال التقني.",
     "Jafar Bdran is a security and social media expert and a tech influencer.",
     SCHEMA_HOME, home_body()),
    ("about.html", "عن جعفر بدران | Jafar Bdran", "About",
     "جعفر بدران باحث أمني وصحفي متخصص في أمن المعلومات والإعلام الرقمي، ينشط في مجال التكنولوجيا والأمن الرقمي منذ عام 2015.",
     "Jafar Bdran is a security researcher and journalist specializing in information security and digital media.",
     SCHEMA_ABOUT, about_body()),
    ("services.html", "الخدمات | جعفر بدران", "Services",
     "تسعة مجالات متخصصة: أمن المعلومات، إدارة المنصات، التسويق الرقمي، مكافحة الابتزاز، الذكاء الاصطناعي، والتحليل الجنائي.",
     "Nine specialized fields: InfoSec, platform management, digital strategy, anti-extortion, AI and forensics.",
     SCHEMA_SERVICE, services_body()),
    ("coverage.html", "التغطيات واللقاءات | جعفر بدران", "Coverage",
     "اللقاءات والتغطيات الموثّقة لجعفر بدران بروابطها الأصلية، والبيانات الرسمية.",
     "Documented interviews and coverage of Jafar Bdran with their original links.",
     SCHEMA_COVERAGE, coverage_body()),
    ("contact.html", "تقديم طلب | جعفر بدران", "Contact",
     "تقديم طلب خدمة أو استشارة أو طلب إعلامي، ويُسجَّل كل طلب برقم قضية تتابعه بنفسك.",
     "Submit a service, consultation or media request; every request gets a case number you can track.",
     SCHEMA_CONTACT, contact_body()),
]

for fname, t_ar, cur, d_ar, d_en, schema, body in PAGES:
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(page(t_ar, t_ar, d_ar, d_en, schema, cur, body))
    print("wrote", fname, len(body))
print("done")
