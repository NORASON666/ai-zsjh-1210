# 產生 docs/assets/figs/dushe.svg：「毒蛇」句——同一個字，算完注意力後變成不同意思
# 要換句子：改 SENT 與 ROLE（ROLE 只標「毒」的位置：字的索引 → 詞性）
import os
SENT = "用毒蛇的毒毒毒蛇，毒蛇會不會被毒毒死？"
ROLE = {1: "形", 4: "名", 5: "動", 6: "形", 9: "形", 15: "名", 16: "動"}
STY = {"形": ("#ffd8a8", "#c2410c", "有毒的"), "動": ("#ffc9de", "#be185d", "去毒（咬）"), "名": ("#c3e6ff", "#1d4ed8", "毒液")}
SHORT = {"形": "有毒", "動": "咬", "名": "毒液"}
F = "'Noto Sans TC','PingFang TC','Microsoft JhengHei',sans-serif"
FS = "'Noto Serif TC','Songti TC',serif"
W, BW, GAP = 1000, 46, 5
x0 = (W - len(SENT) * (BW + GAP) + GAP) / 2
Y1, Y2 = 110, 290
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 460" font-family="{F}" role="img" aria-label="同一個字，看上下文變成不同意思">',
     '<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5c6b8a"/></marker></defs>',
     f'<rect width="{W}" height="460" rx="18" fill="#fbfcff"/>',
     f'<text x="{x0}" y="{Y1-16}" font-size="18" font-weight="700" fill="#5c6b8a">進去之前：七個「毒」都是同一串數字</text>',
     f'<text x="{x0}" y="{Y2-16}" font-size="18" font-weight="700" fill="#5c6b8a">算完注意力：同一個字，變成三種意思</text>']
for i, ch in enumerate(SENT):
    x = x0 + i * (BW + GAP); cx = x + BW / 2
    r = ROLE.get(i)
    punct = ch in "，？"
    # 上排
    fill1 = "#dfe4ee" if r else ("none" if punct else "#ffffff")
    st1 = "none" if (r or punct) else "#c9d2e3"
    o.append(f'<rect x="{x}" y="{Y1}" width="{BW}" height="{BW}" rx="9" fill="{fill1}" stroke="{st1}" stroke-width="2"/>')
    o.append(f'<text x="{cx}" y="{Y1+36}" font-size="28" font-weight="900" fill="#13203a" text-anchor="middle" font-family="{FS}">{ch}</text>')
    # 下排
    if r:
        bg, fg, lab = STY[r]
        o.append(f'<line x1="{cx}" y1="{Y1+BW+8}" x2="{cx}" y2="{Y2-50}" stroke="#5c6b8a" stroke-width="2" marker-end="url(#ar)"/>')
        o.append(f'<rect x="{x}" y="{Y2}" width="{BW}" height="{BW}" rx="9" fill="{bg}" stroke="{fg}" stroke-width="2.5"/>')
        o.append(f'<text x="{cx}" y="{Y2+BW+26}" font-size="17" font-weight="700" fill="{fg}" text-anchor="middle">{SHORT[r]}</text>')
    else:
        o.append(f'<rect x="{x}" y="{Y2}" width="{BW}" height="{BW}" rx="9" fill="{"none" if punct else "#ffffff"}" stroke="{"none" if punct else "#c9d2e3"}" stroke-width="2"/>')
    o.append(f'<text x="{cx}" y="{Y2+36}" font-size="28" font-weight="900" fill="#13203a" text-anchor="middle" font-family="{FS}">{ch}</text>')
o.append(f'<text x="{W/2}" y="{(Y1+BW+Y2)/2-4}" font-size="19" font-weight="700" fill="#2563c9" text-anchor="middle" paint-order="stroke" stroke="#fbfcff" stroke-width="14">注意力：每個字回頭看其他字，把「看到的」混進自己的數字</text>')
lx = W / 2 - 300
for k, (bg, fg, lab) in enumerate(STY.values()):
    nm = ["形容詞", "動詞", "名詞"][k]
    o.append(f'<rect x="{lx+k*210}" y="410" width="26" height="26" rx="6" fill="{bg}" stroke="{fg}" stroke-width="2"/><text x="{lx+k*210+36}" y="430" font-size="18" fill="#13203a">{nm}：{lab}</text>')
o.append("</svg>")
out = os.path.join(os.path.dirname(__file__), "..", "docs", "assets", "figs", "dushe.svg")
open(out, "w").write("\n".join(o))
print(out)
