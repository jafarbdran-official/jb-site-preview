def svg(v):
    raw=open("assets/name-%s.svg"%v,encoding="utf-8").read()
    return raw.replace("<svg ", '<svg class="name-h" aria-hidden="true" ', 1)

blocks=[("١","ثلث كلاسيكي متراكب — تركيب حروفي متداخل، سميك","v1"),
        ("٢","ثلث أنعم وأوسع — تباعد أوضح وأطراف مدبّبة","v2"),
        ("٣","ثلث بلمسة معاصرة — سماكة أنحف، مناسب للشاشات","v3")]
body=""
for num,desc,v in blocks:
    body+=f'''
<div style="position:relative">
  <div style="position:absolute;inset-inline-start:16px;top:14px;z-index:9;background:#c9a45c;color:#0e1621;font-weight:700;padding:4px 12px;font-size:13px">{num}</div>
  <div class="hero2">
    <div class="photo"></div>
    <div class="wrap"><div class="inner">
      <div class="eyebrow">الموقع الرسمي</div>
      {svg(v)}
      <div class="latin">Jafar Bdran</div>
      <p class="desc">{desc}</p>
    </div></div>
  </div>
</div>'''
html=f'''<!DOCTYPE html><html lang="ar" dir="rtl" data-lang="ar" data-theme="dark"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>ثلاث نسخ من الاسم بخط الثلث</title>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600;700&family=Amiri:ital@0;1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css?v=10">
<style>
.hero2 .inner{{padding:20px 0 18px;max-width:min(600px,44vw)}}
.hero2{{height:230px;overflow:hidden}}
.name-h{{display:block;height:74px;width:auto;max-width:100%;margin:6px 0 0}}
.hero2 .latin{{font-size:20px}}
.hero2 .desc{{color:var(--mut);font-size:12.5px;margin:6px 0 0}}
</style>
</head><body>{body}</body></html>'''
open("thuluth.html","w",encoding="utf-8").write(html)
print("rebuilt thuluth.html", len(html))
