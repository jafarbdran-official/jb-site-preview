import uharfbuzz as hb, json, pyclipper
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen

TEXT = "جعفر بدران"
N = 10  # curve flattening steps

def bez(p, t):
    (x0,y0),(x1,y1),(x2,y2) = p
    u=1-t
    return (u*u*x0+2*u*t*x1+t*t*x2, u*u*y0+2*u*t*y1+t*t*y2)

def bez3(p, t):
    (x0,y0),(x1,y1),(x2,y2),(x3,y3)=p
    u=1-t
    return (u**3*x0+3*u*u*t*x1+3*u*t*t*x2+t**3*x3, u**3*y0+3*u*u*t*y1+3*u*t*t*y2+t**3*y3)

def glyph_polys(glyphset, name, dx, dy):
    rec=RecordingPen(); glyphset[name].draw(rec)
    polys=[]; cur=[]
    for verb,pts in rec.value:
        pts=[(x+dx,y+dy) for x,y in pts]
        if verb=="moveTo":
            if cur: polys.append(cur)
            cur=[pts[0]]
        elif verb=="lineTo":
            cur.append(pts[0])
        elif verb=="qCurveTo":
            start=cur[-1]
            seq=[start]+pts
            for i in range(len(seq)-2):
                p0=seq[i]; p1=seq[i+1]; p2=seq[i+2]
                # TrueType off-curve implied points: approximate pairwise
                for k in range(1,N+1):
                    t=k/N
                    cur.append(bez((p0,p1,p2),t))
        elif verb=="curveTo":
            p0=cur[-1]; p1,p2,p3=pts
            for k in range(1,N+1):
                cur.append(bez3((p0,p1,p2,p3),k/N))
        elif verb=="closePath":
            if cur: polys.append(cur); cur=[]
    if cur: polys.append(cur)
    return polys

def shape(font_path, text, tracking=0):
    blob=hb.Blob.from_file_path(font_path); face=hb.Face(blob); font=hb.Font(face)
    buf=hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(font, buf, {"kern":True,"liga":True})
    tt=TTFont(font_path); order=tt.getGlyphOrder(); gs=tt.getGlyphSet()
    x=0; glyphs=[]
    for info,pos in zip(buf.glyph_infos, buf.glyph_positions):
        glyphs.append((order[info.codepoint], x+pos.x_offset, pos.y_offset))
        x += pos.x_advance + tracking
    return glyphs, gs, tt["head"].unitsPerEm

def build(font_path, tracking, erode=0, scale_y=1.0):
    glyphs, gs, upem = shape(font_path, TEXT, tracking)
    polys=[]
    for name,dx,dy in glyphs:
        polys += glyph_polys(gs, name, dx, dy)
    if erode:
        pc=pyclipper.PyclipperOffset()
        pc.AddPaths(polys, pyclipper.JT_ROUND, pyclipper.ET_CLOSEDPOLYGON)
        polys=pc.Execute(-erode)
    xs=[p[0] for poly in polys for p in poly]; ys=[p[1]*scale_y for poly in polys for p in poly]
    x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
    w,h=x1-x0,y1-y0
    d=[]
    for poly in polys:
        poly=[(x-x0,(y1/scale_y-y)*scale_y) if False else (x-x0,(max([q[1] for q in polys[0]])-0)) for x,y in poly]
    # build path with y flip
    d=[]
    for poly in polys:
        pts=[(x-x0, (y1/scale_y - y)*scale_y) for x,y in poly]
        d.append("M"+" L".join(f"{px:.1f},{py:.1f}" for px,py in pts)+" Z")
    return " ".join(d), w, h

VARIANTS=[
 ("v1","fonts/ThuluthJaliHur-Bold.ttf",-40,0,1.0),
 ("v2","fonts/ThuluthHur-Regular.ttf",110,0,1.0),
 ("v3","fonts/ThuluthHur-Regular.ttf",150,26,0.94),
]
out={}
for name,fp,track,erode,sy in VARIANTS:
    d,w,h=build(fp,track,erode,sy)
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-label="جعفر بدران">'
         f'<path fill="#c9a45c" fill-rule="evenodd" d="{d}"/></svg>')
    open(f"assets/name-{name}.svg","w").write(svg)
    out[name]={"w":round(w),"h":round(h),"kb":round(len(svg)/1024,1)}
print(json.dumps(out,indent=1))
