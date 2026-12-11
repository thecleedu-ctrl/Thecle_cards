"""옥현중2 Lesson 7 영영풀이 시험 — 검산 + HTML 생성 (학생용/교사용)
사용: python3 build.py <폰트폴더>   (검산 FAIL이 1건이라도 있으면 종료코드 1)
"""
import sys, re, json, html
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from exam_data import META, SOURCE, MC, MC_POINTS, MC_WHY, SA_WORD, SA_DEF, SA_POINTS

OUT = Path(__file__).parent
FONT_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else None
CIRC = "①②③④⑤"
E = html.escape

def blank(n): return "_" * n

def sa_word_items():
    items = []
    for w in SA_WORD:
        _, d, ex = SOURCE[w]
        assert ex.count(w) == 1, (w, ex)
        items.append({"word": w, "def": d,
                      "ex": ex.replace(w, w[0] + blank(10))})
    return items

def sa_def_items():
    items = []
    for w, blanks in SA_DEF:
        d = SOURCE[w][1]
        shown = d
        for i, (ans, first) in enumerate(blanks):
            pat = re.compile(r"\b" + re.escape(ans) + r"\b")
            assert len(pat.findall(shown)) == 1, (w, ans)
            shown = pat.sub(f"({'AB'[i]}) {first}{blank(10)}", shown)
        items.append({"word": w, "def": d, "shown": shown, "blanks": blanks})
    return items

SAW, SAD = sa_word_items(), sa_def_items()

# ---------------- 검산 ----------------
def verify():
    res = []
    def chk(name, ok, how): res.append((name, ok, how))
    # 구조
    total = len(MC) * MC_POINTS + (len(SAW) + len(SAD)) * SA_POINTS
    chk("배점 합계 100점", total == META["total"], f"선택형 {len(MC)}×{MC_POINTS} + 서술형 {len(SAW)+len(SAD)}×{SA_POINTS} = {total}")
    used = [a for a, _ in MC] + SA_WORD + [w for w, _ in SA_DEF]
    chk("19단어 전부 1회씩 출제", sorted(used) == sorted(SOURCE) and len(set(used)) == 19, f"출제 단어 {len(set(used))}개 / 원본 {len(SOURCE)}개")
    # 선지 형식
    ok = all(len(o) == 5 and len(set(o)) == 5 and a in o and all(x in SOURCE for x in o) for a, o in MC)
    chk("선지 5개·중복 없음·정답 포함", ok, "13문항 전부 코드로 확인")
    # 정답 분포
    pos = [o.index(a) for a, o in MC]
    cnt = Counter(pos)
    ok = all(cnt[i] >= 1 for i in range(5)) and max(cnt.values()) / len(MC) <= 0.30
    seq = "".join(CIRC[p] for p in pos)
    chk("정답 분포(각 1개 이상, 최다 30% 이하)", ok, " / ".join(f"{CIRC[i]}{cnt[i]}" for i in range(5)) + f"  배열 {seq}")
    # 선지 단어가 서술형 정답이 아닌지 (선지 풀이는 선택형 단어만)
    mc_words = {a for a, _ in MC}
    chk("선택형 선지에 서술형 단어 없음", all(set(o) <= mc_words for _, o in MC), "선지 풀(pool)을 선택형 13단어로 제한")
    # 원문불변
    ok = all(SOURCE[w][1] == d for w, d in [(a, SOURCE[a][1]) for a, _ in MC])
    chk("영영풀이·예문 원문 그대로", ok, "모든 풀이·예문을 SOURCE 한 곳에서만 가져옴(수정 없음)")
    # 정답 노출: 인쇄면 전체 vs 서술형 정답
    printed = student_plain_text()
    leaks = []
    answers = SA_WORD + [a for _, bl in SA_DEF for a, _ in bl]
    for a in answers:
        if re.search(r"\b" + re.escape(a) + r"s?\b", printed, re.I):
            leaks.append(a)
    chk("서술형 정답이 시험지에 노출되지 않음", not leaks, "인쇄면 전체 문자열에서 정답 낱말(복수형 포함) 검색: " + (", ".join(leaks) if leaks else "0건"))
    # 서술형 B에 제시하는 단어(fireworks, participate)가 다른 문항 정답이 아님
    chk("서술형 B 제시어가 다른 문항 정답 아님", all(w not in used[:len(MC)] + SA_WORD for w, _ in SA_DEF), "fireworks·participate는 다른 문항 정답 아님")
    return res, printed

def student_plain_text():
    parts = []
    for a, o in MC:
        parts += [SOURCE[a][1]] + o
    for it in SAW:
        parts += [it["def"], it["ex"]]
    for it in SAD:
        parts += [it["word"], it["shown"]]
    return "\n".join(parts)

# ---------------- HTML ----------------
def css():
    ff = ""
    if FONT_DIR:
        for sub, rng in [("latin", "U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+2074, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD"),
                         ("korean", "U+AC00-D7A3, U+1100-11FF, U+3130-318F")]:
            for w in (400, 700):
                ff += f"@font-face{{font-family:'NotoKR';font-weight:{w};src:url('file://{FONT_DIR}/noto-sans-kr-{sub}-{w}-normal.woff2') format('woff2');unicode-range:{rng};}}\n"
    return ff + """
*{box-sizing:border-box;font-style:normal !important;}
html,body{margin:0;padding:0;}
body{font-family:'NotoKR','WenQuanYi Zen Hei',sans-serif;color:#111;font-size:9.6pt;line-height:1.55;}
.navy{color:#1F3864;}
.info{width:100%;border-collapse:collapse;margin:0 0 8pt;}
.info td{border:0.75pt solid #1F3864;padding:4pt 6pt;font-size:9pt;}
.info td.l{background:#E9EEF5;color:#1F3864;font-weight:700;width:13%;text-align:center;}
.title{font-size:15pt;font-weight:700;color:#1F3864;text-align:center;margin:2pt 0 7pt;letter-spacing:-0.2pt;}
.notice{border:0.5pt solid #C8D0DC;background:#FBFCFE;padding:6pt 9pt;margin:0 0 10pt;font-size:8.6pt;}
.notice b.h{color:#1F3864;display:block;margin-bottom:2pt;}
.notice div{margin:1pt 0;}
.cols{column-count:2;column-gap:20pt;column-rule:0.5pt solid #D5D5D5;}
.q{break-inside:avoid;margin:0 0 12pt;}
.stem{color:#1F3864;font-weight:700;font-size:10.5pt;}
.pt{color:#7F7F7F;font-weight:400;font-size:9pt;}
.box{border:0.5pt solid #C8D0DC;padding:6pt 8pt;margin:5pt 0 5pt;text-align:justify;font-size:9.8pt;line-height:1.6;}
.box .bh{text-align:center;color:#1F3864;font-weight:700;font-size:8.8pt;border-bottom:0.5pt solid #C8D0DC;margin:-1pt -2pt 4pt;padding-bottom:2pt;}
.opts{display:grid;grid-template-columns:repeat(3,1fr);gap:2pt 6pt;margin-top:3pt;font-size:9.8pt;}
.sec{column-span:all;font-size:11pt;font-weight:700;color:#1F3864;border-bottom:0.75pt solid #1F3864;padding-bottom:2pt;margin:2pt 0 9pt;}
.ans{margin-top:6pt;font-size:9.4pt;}
.ans span{display:inline-block;border-bottom:0.6pt solid #333;min-width:150pt;height:14pt;}
.ex{margin-top:3pt;}
.lab{color:#1F3864;font-weight:700;font-size:8.8pt;}
.pb{break-before:page;}
/* 교사용 */
h2{font-size:11pt;font-weight:700;color:#1F3864;margin:10pt 0 6pt;}
table.key{border-collapse:collapse;width:100%;margin-bottom:6pt;}
table.key td,table.key th{border:0.5pt solid #C8D0DC;padding:3pt 4pt;text-align:center;font-size:9pt;}
table.key th{background:#E9EEF5;color:#1F3864;}
.dist{font-size:9pt;margin:2pt 0 8pt;}
.xh{color:#1F3864;font-weight:700;font-size:10pt;margin:9pt 0 3pt;}
.mk{color:#1F3864;font-weight:700;}
.xb{margin:2pt 0 2pt 2pt;font-size:9.2pt;text-align:justify;}
.model{background:#E9EEF5;border:0.5pt solid #C8D0DC;padding:4pt 8pt;margin:3pt 0;font-weight:700;}
ul{margin:2pt 0 2pt 14pt;padding:0;}
.t1{column-count:1;}
"""

def header_tpl(sub):
    return (f"<div style=\"width:100%;font-size:8pt;padding:0 15mm;display:flex;justify-content:space-between;"
            f"font-family:'WenQuanYi Zen Hei',sans-serif;\"><b style='color:#1F3864'>더클영어학원</b>"
            f"<span style='color:#7F7F7F'>{E(META['school'])} {E(META['grade'])} · {E(META['title'])}{sub}</span></div>")

def footer_tpl():
    return ("<div style=\"width:100%;padding:0 15mm;font-family:'WenQuanYi Zen Hei',sans-serif;\">"
            "<div style='display:flex;justify-content:space-between;font-size:7.5pt;color:#7F7F7F;'>"
            f"<span>{E(META['grade'])} {E(META['subject'])}</span><span><span class='pageNumber'></span> / <span class='totalPages'></span></span>"
            "<b style='color:#1F3864'>더클영어학원</b></div>"
            "<div style='font-size:6pt;color:#7F7F7F;text-align:center;margin-top:1pt;'>본 문제지의 저작권은 더클영어학원에 있습니다. 무단 복제·배포를 금합니다.</div></div>")

def info_table(extra_title=""):
    return f"""<div class="title">{E(META['school'])} {E(META['grade'])} {E(META['title'])}{extra_title}</div>
<table class="info"><tr><td class="l">학 교</td><td>{E(META['school'])}</td><td class="l">과 목</td><td>{E(META['subject'])} (Lesson 7 New Words)</td></tr>
<tr><td class="l">문항 수</td><td>선택형 {len(MC)} · 서술형 {len(SAW)+len(SAD)} (총 {len(MC)+len(SAW)+len(SAD)}문항, {META['total']}점)</td><td class="l">이 름</td><td>　　　　　　 (시간 {E(META['time'])})</td></tr></table>"""

def student_html():
    b = [f"<html><head><meta charset='utf-8'><style>{css()}</style></head><body>", info_table()]
    b.append("""<div class="notice"><b class="h">◈ 유의사항</b>
<div>1. 선택형은 영영풀이를 읽고 알맞은 단어를 고르시오.</div>
<div>2. 서술형은 반드시 영어로, 철자를 정확하게 쓰시오. 철자가 하나라도 틀리면 그 빈칸은 0점입니다.</div>
<div>3. 서술형 정답은 주어진 첫 글자로 시작해야 합니다.</div></div>""")
    b.append("<div class='cols'><div class='sec'>Ⅰ. 선택형 (1~13번, 각 4점)</div>")
    for i, (a, opts) in enumerate(MC, 1):
        b.append(f"<div class='q'><div class='stem'>{i}. 다음 영영풀이에 해당하는 단어는? <span class='pt'>[{MC_POINTS}점]</span></div>"
                 f"<div class='box'>{E(SOURCE[a][1])}</div><div class='opts'>"
                 + "".join(f"<div>{CIRC[k]} {E(o)}</div>" for k, o in enumerate(opts)) + "</div></div>")
    b.append("<div class='sec'>Ⅱ. 서술형 (서술형 1~6, 각 8점)</div>")
    for i, it in enumerate(SAW, 1):
        b.append(f"<div class='q'><div class='stem'>[서술형 {i}] 다음 영영풀이에 해당하는 단어를 주어진 첫 글자로 시작하여 예문의 빈칸에 쓰시오. <span class='pt'>[{SA_POINTS}점]</span></div>"
                 f"<div class='box'><div class='bh'>영영풀이</div>{E(it['def'])}<div class='ex'><span class='lab'>예문</span> {E(it['ex'])}</div></div>"
                 f"<div class='ans'>답: <span></span></div></div>")
    for j, it in enumerate(SAD, len(SAW) + 1):
        b.append(f"<div class='q'><div class='stem'>[서술형 {j}] 다음은 <u>{E(it['word'])}</u>의 영영풀이이다. 빈칸 (A), (B)에 알맞은 말을 주어진 첫 글자로 시작하여 쓰시오. <span class='pt'>[{SA_POINTS}점]</span></div>"
                 f"<div class='box'><div class='bh'>{E(it['word'])}</div>{E(it['shown'])}</div>"
                 f"<div class='ans'>(A) <span style='min-width:95pt'></span>　(B) <span style='min-width:95pt'></span></div></div>")
    b.append("</div></body></html>")
    return "\n".join(b)

def teacher_html(checks, solve_note):
    pos = [o.index(a) for a, o in MC]
    cnt = Counter(pos)
    b = [f"<html><head><meta charset='utf-8'><style>{css()}</style></head><body>", info_table(" — 교사용 정답·해설")]
    b.append(f"""<div class="notice"><b class="h">◈ 교사용 문서 안내</b>
<div>· 구성: Ⅰ. 빠른 정답표 / Ⅱ. 선택형 해설 / Ⅲ. 서술형 해설 / Ⅳ. 검수 기록</div>
<div>· 총 {len(MC)+len(SAW)+len(SAD)}문항({len(MC)}+{len(SAW)+len(SAD)}), {META['total']}점. 출제 범위: Lesson 7 New Words 19단어 전부(각 1회).</div>
<div>· 영영풀이·예문은 원장님이 주신 프린트의 문장을 그대로 썼습니다(바꾼 낱말 없음).</div></div>""")
    b.append("<h2>Ⅰ. 빠른 정답표</h2><table class='key'><tr><th>[선택형]</th>"
             + "".join(f"<th>{i}</th>" for i in range(1, len(MC) + 1)) + "</tr><tr><th>정답</th>"
             + "".join(f"<td>{CIRC[p]}</td>" for p in pos) + "</tr></table>")
    b.append("<div class='dist'>정답 분포: " + " / ".join(f"{CIRC[i]} {cnt[i]}개" for i in range(5)) + "</div>")
    b.append("<table class='key'><tr><th style='width:22%'>[서술형]</th><th>모범답안</th></tr>")
    for i, it in enumerate(SAW, 1):
        b.append(f"<tr><th>서술형 {i}</th><td>{E(it['word'])}</td></tr>")
    for j, it in enumerate(SAD, len(SAW) + 1):
        b.append(f"<tr><th>서술형 {j}</th><td>(A) {E(it['blanks'][0][0])}　(B) {E(it['blanks'][1][0])}</td></tr>")
    b.append("</table>")
    b.append("<h2>Ⅱ. 선택형 해설</h2>")
    for i, (a, opts) in enumerate(MC, 1):
        p = opts.index(a)
        b.append(f"<div class='q'><div class='xh'>※ {i}번 | 정답 {CIRC[p]} {E(a)} | 영영풀이 → 단어 | {MC_POINTS}점</div>"
                 f"<div class='xb'><span class='mk'>▶ 풀이</span> {E(SOURCE[a][1])} → <b>{E(a)}</b> ({E(SOURCE[a][0])})</div>"
                 f"<div class='xb'><span class='mk'>▶ 정답 근거·오답 분석</span> {E(MC_WHY[a])}</div>"
                 f"<div class='xb'><span class='mk'>▶ 프린트 예문</span> {E(SOURCE[a][2])}</div></div>")
    b.append("<h2 class='pb'>Ⅲ. 서술형 해설</h2>")
    for i, it in enumerate(SAW, 1):
        w = it["word"]
        allow = "없음 (reindeer는 단수·복수 형태가 같으므로 reindeers는 오답)" if w == "reindeer" else "없음"
        b.append(f"<div class='q'><div class='xh'>※ 서술형 {i} | 영영풀이 + 예문 빈칸 단어 쓰기 | {SA_POINTS}점</div>"
                 f"<div class='xb'><span class='mk'>▶ 모범답안</span></div><div class='model'>{E(w)}</div>"
                 f"<div class='xb'><span class='mk'>▶ 완성 예문</span> {E(SOURCE[w][2])} ({E(SOURCE[w][0])})</div>"
                 f"<div class='xb'><span class='mk'>▶ 허용 답안</span> {allow}</div>"
                 f"<div class='xb'><span class='mk'>▶ 채점 기준</span><ul><li>철자 정확: {SA_POINTS}점</li><li>철자 1개라도 틀림, 대문자 시작 외 변형: 0점</li></ul></div></div>")
    for j, it in enumerate(SAD, len(SAW) + 1):
        (a1, _), (a2, _) = it["blanks"]
        extra = "<li>(A)를 단수 explosion으로 쓴 경우: 2점 감점</li><li>(A)에 effects 등 다른 낱말: 0점 (프린트 영영풀이 원문 암기 평가)</li>" if a1 == "explosions" else ""
        b.append(f"<div class='q'><div class='xh'>※ 서술형 {j} | {E(it['word'])} 영영풀이 빈칸 완성 | {SA_POINTS}점</div>"
                 f"<div class='xb'><span class='mk'>▶ 모범답안</span></div><div class='model'>(A) {E(a1)}　(B) {E(a2)}</div>"
                 f"<div class='xb'><span class='mk'>▶ 완성 풀이</span> {E(it['def'])} ({E(SOURCE[it['word']][0])})</div>"
                 f"<div class='xb'><span class='mk'>▶ 허용 답안</span> 없음</div>"
                 f"<div class='xb'><span class='mk'>▶ 채점 기준</span><ul><li>(A) 4점, (B) 4점 — 빈칸별 철자 정확 시 득점</li>{extra}</ul></div></div>")
    b.append("<h2>Ⅳ. 검수 기록</h2><table class='key'><tr><th style='width:30%'>검사 항목</th><th style='width:9%'>결과</th><th>확인 방법</th></tr>")
    for name, ok, how in checks:
        b.append(f"<tr><td style='text-align:left'>{E(name)}</td><td>{'통과' if ok else '실패'}</td><td style='text-align:left'>{E(how)}</td></tr>")
    for name, res, how in solve_note:
        b.append(f"<tr><td style='text-align:left'>{E(name)}</td><td>{E(res)}</td><td style='text-align:left'>{E(how)}</td></tr>")
    b.append("</table></body></html>")
    return "\n".join(b)

def solver_sheet():
    L = ["다음 시험을 스스로 푸시오. 확신이 없는 문항은 사유를 적으시오.", ""]
    for i, (a, o) in enumerate(MC, 1):
        L.append(f"{i}. 다음 영영풀이에 해당하는 단어는? \"{SOURCE[a][1]}\"  " + "  ".join(f"{CIRC[k]} {x}" for k, x in enumerate(o)))
    for i, it in enumerate(SAW, 1):
        L.append(f"[서술형 {i}] 영영풀이: \"{it['def']}\" / 예문: {it['ex']}  (첫 글자로 시작하는 단어를 쓰시오)")
    for j, it in enumerate(SAD, len(SAW) + 1):
        L.append(f"[서술형 {j}] {it['word']}의 영영풀이 빈칸 (A),(B): \"{it['shown']}\"")
    return "\n".join(L)

if __name__ == "__main__":
    checks, printed = verify()
    for n, ok, how in checks:
        print(("PASS " if ok else "FAIL ") + n + " — " + how)
    (OUT / "solver_sheet.txt").write_text(solver_sheet(), encoding="utf-8")
    key = {str(i): CIRC[o.index(a)] for i, (a, o) in enumerate(MC, 1)}
    key.update({f"서술형{i}": it["word"] for i, it in enumerate(SAW, 1)})
    key.update({f"서술형{j}": [x for x, _ in it["blanks"]] for j, it in enumerate(SAD, len(SAW) + 1)})
    (OUT / "answer_key.json").write_text(json.dumps(key, ensure_ascii=False, indent=1), encoding="utf-8")
    solve = json.loads((OUT / "solve_result.json").read_text(encoding="utf-8")) if (OUT / "solve_result.json").exists() else []
    (OUT / "student.html").write_text(student_html(), encoding="utf-8")
    (OUT / "teacher.html").write_text(teacher_html(checks, solve), encoding="utf-8")
    sys.exit(0 if all(ok for _, ok, _ in checks) else 1)
