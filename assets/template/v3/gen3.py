#!/usr/bin/env python3
"""Generator slajdow IG krzyzu.studio, styl v3 "jasny z naklejkami" (wybor Krzyzu 21.12.2026).
Uzycie: python3 gen3.py spec.json -> <id>_<n>.html (1080x1350), rolki: okladka 1080x1920.
Katalog roboczy: f/ (fontsource), logo.png, ikony3/<nazwa>.png, portrety p_*.png, zrzuty.
Typy: cover, point, list, versus, phone, stat, quote, cta, reelcover.
W tekstach <g>..</g> = gradient, <m>..</m> = zakreslacz.
"""
import json, sys

FONTS = ''.join(f'<link rel=stylesheet href="f/node_modules/@fontsource/{p}.css">' for p in
                ['sora/700', 'sora/800', 'inter/400', 'inter/500', 'inter/600', 'jetbrains-mono/500'])
GRAD = 'linear-gradient(100deg,#2BC8FF,#4D68FF 55%,#A43CFF)'
CSS = f'''<style>
*{{box-sizing:border-box;margin:0}}
body{{width:1080px;height:VHpx;overflow:hidden;font-family:Inter;position:relative;background:#F7F8FC;color:#171925}}
body.dark{{background:#101222;color:#fff}}
.dots{{position:absolute;inset:0;background-image:radial-gradient(rgba(23,25,37,.07) 1.3px,transparent 1.3px);background-size:22px 22px}}
.dark .dots{{background-image:radial-gradient(rgba(255,255,255,.06) 1.3px,transparent 1.3px)}}
h1{{font-family:Sora;font-weight:800;letter-spacing:-.035em;line-height:1}}
.gr{{background:{GRAD};-webkit-background-clip:text;color:transparent}}
.mk{{background:linear-gradient(transparent 60%,#cfd6ff 60%);color:#171925;font-weight:600}}
.dark .mk{{background:linear-gradient(transparent 60%,rgba(103,88,232,.75) 60%);color:#fff}}
.mono{{font-family:"JetBrains Mono";font-weight:500;letter-spacing:.16em;text-transform:uppercase;font-size:22px}}
.lbl{{display:inline-block;border:2px solid #171925;background:#fff;border-radius:999px;padding:12px 22px}}
.dark .lbl{{border-color:#fff;background:transparent;color:#fff}}
.lbl.red{{border-color:#E0395A;color:#E0395A}}.lbl.blue{{border-color:#4D68FF;color:#4D68FF}}
p.b{{font-size:38px;line-height:1.38;color:#515668}}
.dark p.b{{color:#C7CBF0}}
.pad{{position:absolute;left:72px;right:72px}}
.ico{{position:absolute}}
.card{{background:#fff;border:2px solid #171925;border-radius:28px;box-shadow:8px 8px 0 #171925}}
.row{{display:flex;align-items:center;gap:24px;padding:22px 28px;font-size:32px;font-weight:500;line-height:1.25}}
.row+.row{{border-top:2px solid #E3E6EF}}
.row img{{width:76px;height:76px;object-fit:contain;flex:none}}
.btn{{display:inline-flex;align-items:center;gap:16px;padding:28px 46px;border-radius:999px;background:{GRAD};color:#fff;font-family:Sora;font-weight:700;font-size:34px;border:2px solid #171925;box-shadow:6px 6px 0 #171925}}
.dark .btn{{border-color:#fff;box-shadow:6px 6px 0 rgba(255,255,255,.9)}}
.foot{{position:absolute;left:72px;right:72px;bottom:64px;display:flex;justify-content:space-between;align-items:center}}
.logo{{background:#101222;border-radius:999px;padding:14px 24px;display:flex}}
.logo img{{height:36px}}
.dark .logo{{background:transparent;padding:0}}.dark .logo img{{height:44px}}
.next{{font-family:Sora;font-weight:700;font-size:28px}}
.next span{{color:#6758E8}}
.next.pill{{background:#fff;color:#171925;border:2px solid #171925;border-radius:999px;padding:14px 26px;box-shadow:5px 5px 0 #171925}}
.stk{{filter:drop-shadow(10px 0 0 #fff) drop-shadow(-10px 0 0 #fff) drop-shadow(0 10px 0 #fff) drop-shadow(0 -10px 0 #fff) drop-shadow(6px 8px 0 rgba(23,25,37,.9))}}
.shot{{border:2px solid #171925;border-radius:22px;overflow:hidden;box-shadow:8px 8px 0 #171925;background:#fff}}
.shot img{{display:block;width:100%}}
.phone{{position:absolute;border:3px solid #171925;border-radius:56px;padding:14px;background:#171925;box-shadow:12px 12px 0 #4D68FF}}
.phone div{{width:100%;height:100%;border-radius:42px;overflow:hidden;background:#000}}
.phone img{{display:block;width:100%}}
</style>'''


def t(s):
    return ((s or '').replace('<g>', '<span class=gr>').replace('</g>', '</span>')
            .replace('<m>', '<span class=mk>').replace('</m>', '</span>'))


def head(s, n, N):
    lab = s.get('label', '')
    cls = 'mono lbl ' + s.get('labelkind', '')
    cnt = f'{n} / {N}' if N > 1 else '@krzyzu.studio'
    return (f'<div class=pad style="top:72px;display:flex;justify-content:space-between;align-items:center">'
            f'<div class="{cls}">{lab}</div><div class=mono style="color:#777C8E">{cnt}</div></div>')


def foot(s, n, N):
    if N > 1 and n < N:
        right = f'<div class="next {"pill" if s.get("type") == "cover" else ""}">{s.get("next", "Dalej")} <span>→</span></div>'
    elif N == 1 and s.get('portrait'):
        right = ''  # pojedynczy post z portretem: podpis konta jest juz w naglowku, tu wchodzilby na portret
    else:
        right = '<div class=mono style="color:#777C8E">@krzyzu.studio</div>'
    return f'<div class=foot><div class=logo><img src="logo.png"></div>{right}</div>'


def ico(name, css):
    return f'<img class=ico src="ikony3/{name}.png" style="{css}">'


def slide(s, n, N):
    ty = s['type']
    dark = s.get('dark', ty in ('cta',))
    H = 1920 if ty == 'reelcover' else 1350
    o = [f'<!doctype html><meta charset=utf-8>{FONTS}{CSS.replace("VH", str(H))}<body class="{"dark" if dark else ""}"><div class=dots></div>']
    if ty == 'cover':
        if s.get('portrait'):
            o.append(f'<div style="position:absolute;right:-120px;bottom:-40px;width:760px;height:760px;border-radius:50%;background:{GRAD};opacity:.9"></div>')
            o.append(f'<img class=stk src="{s["portrait"]}" style="position:absolute;left:{s.get("pleft", 470)}px;top:{s.get("ptop", 500)}px;height:{s.get("ph", 900)}px">')
        if s.get('icon'):
            o.append(ico(s['icon'], s.get('iconcss', 'right:60px;bottom:210px;width:380px;transform:rotate(8deg)')))
        o.append(head(s, n, N))
        o.append(f'<div class=pad style="top:{s.get("top", 190)}px"><h1 style="font-size:{s.get("size", 120)}px;width:{s.get("hw", 936)}px">{t(s["h"])}</h1>'
                 f'<p class=b style="margin-top:34px;width:{s.get("subw", 520)}px">{t(s.get("sub", ""))}</p></div>')
        s = dict(s, next=s.get('next', 'Przesuń'))
    elif ty == 'point':
        o.append(head(s, n, N))
        o.append(f'<div style="position:absolute;left:60px;top:150px;font-family:Sora;font-weight:800;font-size:400px;line-height:1;letter-spacing:-.06em;padding-right:.1em" class=gr>{s["num"]}</div>')
        if s.get('icon'):
            o.append(ico(s['icon'], s.get('iconcss', 'right:60px;top:230px;width:400px;transform:rotate(7deg)')))
        o.append(f'<div class=pad style="top:{s.get("top", 620)}px"><h1 style="font-size:{s.get("size", 112)}px">{t(s["h"])}</h1>'
                 f'<p class=b style="margin-top:32px;width:{s.get("bodyw", 900)}px">{t(s["body"])}</p>'
                 + (f'<div class=mono style="margin-top:36px;display:inline-block;background:#101222;color:#fff;border-radius:14px;padding:16px 22px;letter-spacing:.08em;text-transform:none;font-size:26px">{s["tip"]}</div>' if s.get('tip') else '') + '</div>')
    elif ty == 'list':
        o.append(head(s, n, N))
        if s.get('icon'):
            o.append(ico(s['icon'], s.get('iconcss', 'right:60px;top:150px;width:250px;transform:rotate(8deg)')))
        rows = ''.join(f'<div class=row><img src="ikony3/{i}.png"><div>{t(x)}</div></div>' for i, x in s['items'])
        o.append(f'<div class=pad style="top:190px"><h1 style="font-size:{s.get("size", 100)}px;width:{s.get("hw", 700)}px">{t(s["h"])}</h1>'
                 f'<div class=card style="margin-top:50px">{rows}</div>'
                 + (f'<p class=b style="margin-top:34px;font-size:32px">{t(s["note"])}</p>' if s.get('note') else '') + '</div>')
    elif ty == 'versus':
        o.append(head(s, n, N))
        cols = ''
        for sd in s['sides']:
            k = sd.get('kind', 'blue')
            cols += (f'<div style="flex:1;display:flex;flex-direction:column;gap:18px"><div><span class="mono lbl {k}">{sd["label"]}</span></div>'
                     f'<div class=shot style="{"filter:grayscale(.7);opacity:.9" if k == "red" else ""}"><img src="{sd["image"]}"></div>'
                     f'<div style="font-family:Sora;font-weight:800;font-size:{sd.get("rsize", 36)}px;letter-spacing:-.02em;{"color:#E0395A" if k == "red" else ""}">{t(sd["result"])}</div>'
                     f'<div style="font-size:25px;color:#515668;line-height:1.35">{sd.get("note", "")}</div></div>')
        o.append(f'<div class=pad style="top:180px"><h1 style="font-size:{s.get("size", 84)}px">{t(s["h"])}</h1></div>')
        o.append(f'<div class=pad style="top:{s.get("colstop", 400)}px;display:flex;gap:40px">{cols}</div>')
    elif ty == 'phone':
        o.append(head(s, n, N))
        o.append(f'<div class=phone style="left:{s.get("phleft", 590)}px;top:{s.get("phtop", 200)}px;width:410px;height:880px;transform:rotate({s.get("rot", 4)}deg)"><div><img src="{s["shot"]}"></div></div>')
        o.append(f'<div class=pad style="top:210px;right:530px"><h1 style="font-size:{s.get("size", 84)}px">{t(s["h"])}</h1>'
                 f'<p class=b style="margin-top:30px;font-size:34px">{t(s.get("sub", ""))}</p></div>')
    elif ty == 'stat':
        o.append(head(s, n, N))
        if s.get('icon'):
            o.append(ico(s['icon'], s.get('iconcss', 'right:60px;top:200px;width:330px;transform:rotate(8deg)')))
        o.append(f'<div class=pad style="top:{s.get("top", 190)}px"><div class=gr style="font-family:Sora;font-weight:800;font-size:{s.get("numsize", 340)}px;line-height:.95;letter-spacing:-.06em;display:inline-block;padding-right:.1em">{s["num"]}</div>'
                 f'<h1 style="font-size:{s.get("size", 84)}px;margin-top:10px;width:{s.get("hw", 900)}px">{t(s["h"])}</h1>'
                 f'<p class=b style="margin-top:30px;width:{s.get("subw", 860)}px">{t(s.get("sub", ""))}</p></div>')
    elif ty == 'quote':
        o.append(head(s, n, N))
        if s.get('icon'):
            o.append(ico(s['icon'], s.get('iconcss', 'right:70px;top:170px;width:260px;transform:rotate(10deg)')))
        o.append(f'<div class=pad style="top:{s.get("top", 330)}px"><h1 style="font-size:{s.get("size", 104)}px;line-height:1.02">{t(s["h"])}</h1>'
                 f'<div style="margin-top:44px;width:200px;height:10px;border-radius:10px;background:{GRAD}"></div>'
                 f'<p class=b style="margin-top:40px;width:{s.get("subw", 880)}px">{t(s.get("sub", ""))}</p>'
                 f'<div class=mono style="margin-top:34px;color:#777C8E">Krzyżu · krzyzu.studio</div></div>')
    elif ty == 'cta':
        o.append(head(s, n, N))
        if s.get('icon'):
            o.append(ico(s['icon'], s.get('iconcss', 'right:60px;top:170px;width:300px;transform:rotate(8deg)')))
        o.append(f'<div class=pad style="top:{s.get("top", 400)}px"><h1 style="font-size:{s.get("size", 100)}px">{t(s["h"])}</h1>'
                 f'<p class=b style="margin-top:32px;width:860px">{t(s["body"])}</p>'
                 f'<div class=btn style="margin-top:46px">{s["btn"]}</div>'
                 + (f'<p style="margin-top:44px;font-size:30px;line-height:1.35;color:#C7CBF0;width:860px">{t(s["send"])}</p>' if s.get('send') else '') + '</div>')
    elif ty == 'reelcover':
        # 1080x1920; srodek 1080x1350 (od 285 do 1635) widac w siatce profilu
        o.append(f'<div style="position:absolute;right:-160px;top:860px;width:820px;height:820px;border-radius:50%;background:{GRAD};opacity:.9"></div>')
        if s.get('portrait'):
            o.append(f'<img class=stk src="{s["portrait"]}" style="position:absolute;left:{s.get("pleft", 420)}px;top:{s.get("ptop", 900)}px;height:{s.get("ph", 1020)}px">')
        if s.get('icon'):
            o.append(ico(s['icon'], s.get('iconcss', 'left:72px;top:1250px;width:260px;transform:rotate(-8deg)')))
        o.append(f'<div class=pad style="top:340px"><div class="mono lbl">{s.get("label", "Rolka")}</div>'
                 f'<h1 style="font-size:{s.get("size", 116)}px;margin-top:40px">{t(s["h"])}</h1></div>')
        o.append('<div style="position:absolute;left:72px;top:1540px" class=logo><img src="logo.png"></div>')
        o.append('</body>')
        return ''.join(o)
    o.append(foot(s, n, N))
    return ''.join(o)


if __name__ == '__main__':
    spec = json.load(open(sys.argv[1], encoding='utf-8'))
    ids = []
    for post in spec:
        N = len(post['slides'])
        for k, s in enumerate(post['slides'], 1):
            sid = f'{post["id"]}_{k}'
            open(sid + '.html', 'w', encoding='utf-8').write(slide(s, k, N))
            ids.append(sid)
    print(' '.join(ids))
