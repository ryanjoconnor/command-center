"""O'Connor Command Center README graphics.

Every item, date and sender shown here is invented. No real mail, name, school or account appears.
"""
import pathlib
import sys
from kit import *  # noqa: F403

OUT = sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).resolve().parent.parent / "assets")
CARD = FOREST  # the site's Command Center card
PHONE = "#0e0f0f"


def accent(theme):
    """The card's green, lifted on the dark theme so it reads on near-black."""
    return FOREST if theme == "light" else "#6fae94"


def anim_kit(T):
    k = lambda sec: f"{max(0.0, min(sec, T)) / T:.4f}"
    def anim(attr, values, times):
        return (f"<animate attributeName='{attr}' dur='{T}s' repeatCount='indefinite' "
                f"values='{values}' keyTimes='{';'.join(times)}'/>")
    def window(t0, t1, ramp=.15):
        """Opacity 0, up at t0, down at t1."""
        return anim("opacity", "0;0;1;1;0;0", ["0", k(t0), k(t0 + ramp), k(t1 - ramp), k(t1), "1"])
    def travel(path, t0, t1):
        """Move along `path` between t0 and t1, parked at the ends otherwise."""
        return (f"<animateMotion dur='{T}s' repeatCount='indefinite' path='{path}' calcMode='linear' "
                f"keyPoints='0;0;1;1' keyTimes='0;{k(t0)};{k(t1)};1'/>")
    return k, anim, window, travel


# ---------------------------------------------------------------- hero

def hero():
    p = PAPER
    picks = [0, 2, 3, 6]
    css = (".pick{opacity:0;animation:fadein .5s ease-out forwards}"
           ".item{opacity:0;animation:rise .6s cubic-bezier(.16,1,.3,1) forwards}"
           "@keyframes fadein{to{opacity:1}}"
           "@keyframes rise{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}"
           + "".join(f".k{i}{{animation-delay:{0.5 + i * 0.45:.2f}s}}" for i in range(4))
           + "".join(f".i{i}{{animation-delay:{0.8 + i * 0.32:.2f}s}}" for i in range(10)))
    b = []
    # the shared inbox: everything already read
    x, y, w, h = 652, 100, 232, 420
    b.append(text(x, 84, "THE SHARED INBOX", size=13.5, weight=700, fill=p, ls=2.2, opacity=.6))
    b.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='16' fill='{p}' fill-opacity='.07' stroke='{p}' stroke-opacity='.16'/>")
    b.append(text(x + 18, y + 32, "Inbox", size=16, weight=600, fill=p, opacity=.92))
    b.append(text(x + w - 18, y + 32, "0 unread", size=13.5, weight=600, fill=p, opacity=.55, anchor="end"))
    b.append(f"<line x1='{x}' y1='{y+48}' x2='{x+w}' y2='{y+48}' stroke='{p}' stroke-opacity='.12'/>")
    widths = [(78, 150), (62, 168), (90, 128), (70, 160), (84, 140), (58, 170), (76, 120), (66, 150)]
    rows_y = []
    for i, (sw, bw) in enumerate(widths):
        ry = y + 56 + i * 44
        rows_y.append(ry + 22)
        if i in picks:
            j = picks.index(i)
            b.append(f"<g class='pick k{j} anim'><rect x='{x+6}' y='{ry+3}' width='{w-12}' height='38' rx='9' fill='{p}' fill-opacity='.11'/>"
                     f"<rect x='{x+8}' y='{ry+10}' width='3' height='24' rx='1.5' fill='{RED}'/></g>")
        b.append(f"<rect x='{x+20}' y='{ry+12}' width='{sw}' height='7' rx='3.5' fill='{p}' fill-opacity='.36'/>")
        b.append(f"<rect x='{x+20}' y='{ry+26}' width='{bw}' height='6' rx='3' fill='{p}' fill-opacity='.2'/>")
        b.append(f"<rect x='{x+w-42}' y='{ry+12}' width='24' height='6' rx='3' fill='{p}' fill-opacity='.2'/>")
        if i < len(widths) - 1:
            b.append(f"<line x1='{x+14}' y1='{ry+44}' x2='{x+w-14}' y2='{ry+44}' stroke='{p}' stroke-opacity='.06'/>")

    # the phone
    fx, fy, fw, fh = 944, 56, 262, 508
    sx, sy, sw_, sh = fx + 10, fy + 10, fw - 20, fh - 20
    L, R = sx + 14, sx + sw_ - 14
    b.append(f"<rect x='{fx}' y='{fy}' width='{fw}' height='{fh}' rx='42' fill='{PHONE}'/>")
    b.append(f"<rect x='{fx}' y='{fy}' width='{fw}' height='{fh}' rx='42' fill='none' stroke='{p}' stroke-opacity='.18'/>")
    b.append(f"<rect x='{sx}' y='{sy}' width='{sw_}' height='{sh}' rx='33' fill='{PAPER}'/>")
    b.append(f"<rect x='{sx+sw_/2-31}' y='{sy+11}' width='62' height='18' rx='9' fill='{PHONE}'/>")
    # header band
    b.append(f"<g class='item i0 anim'>{text(L, 120, 'Today', size=12.5, weight=600, fill=MUTED)}"
             f"{text(L, 152, '2 late', size=31, weight=600, fill=TONE_RED, ls=-1)}"
             f"{text(L, 173, '3 due this week', size=13, weight=500, fill=MUTED)}</g>")
    b.append(f"<line x1='{L}' y1='{188}' x2='{R}' y2='{188}' stroke='{INK}' stroke-opacity='.10'/>")
    # next up
    b.append(f"<g class='item i1 anim'>{text(L, 210, 'NEXT UP', size=10.5, weight=700, fill=MUTED, ls=1.4)}"
             f"<rect x='{L-3}' y='218' width='{R-L+6}' height='56' rx='11' fill='{FOREST}' fill-opacity='.09' stroke='{FOREST}' stroke-opacity='.22'/>"
             f"{text(L+11, 242, 'Return the field trip form', size=13.5, weight=600, fill=INK)}"
             f"{text(L+11, 261, 'Due tomorrow · School', size=11.5, weight=500, fill=MUTED)}</g>")
    # to do
    def row(yy, title, when, cls, *, box=True, hot=False, dot=None):
        s = f"<g class='item {cls} anim'>"
        if dot:
            s += f"<circle cx='{L+3}' cy='{yy-4.5}' r='3' fill='{dot}'/>"
        s += text(L + (12 if dot else 0), yy, title, size=13, weight=500, fill=INK)
        s += text(R - (20 if box else 0), yy, when, size=11.5, weight=600 if hot else 500,
                  fill=TONE_RED if hot else MUTED, anchor="end")
        if box:
            s += f"<rect x='{R-11}' y='{yy-10.5}' width='11' height='11' rx='2.5' fill='none' stroke='{INK}' stroke-opacity='.45' stroke-width='1.3'/>"
        return s + "</g>"
    b.append(f"<g class='item i2 anim'>{text(L, 304, 'TO DO', size=10.5, weight=700, fill=MUTED, ls=1.4)}</g>")
    b.append(row(328, "Top up the lunch balance", "Late", "i3", hot=True, dot=TONE_RED))
    b.append(row(355, "RSVP to a birthday party", "Fri", "i4", dot=TONE_RED))
    b.append(row(382, "Order class photos", "Mon", "i5", dot=TONE_RED))
    # worth knowing
    b.append(f"<g class='item i6 anim'>{text(L, 416, 'WORTH KNOWING', size=10.5, weight=700, fill=MUTED, ls=1.4)}</g>")
    b.append(row(440, "Early dismissal", "Wed 12:30", "i7", box=False, dot=FOREST))
    b.append(row(467, "Winter concert", "Dec 18", "i7", box=False, dot=FOREST))
    # partner handled
    b.append(f"<g class='item i8 anim'>{text(L, 500, 'MY PARTNER HANDLED', size=10.5, weight=700, fill=MUTED, ls=1.4)}"
             f"{check_icon(L+6, 520, 6.5, ring=FOREST, tick=PAPER)}"
             f"{text(L+19, 524.5, 'Done: dentist confirmed', size=13, weight=500, fill=MUTED)}</g>")
    b.append(f"<rect x='{sx+sw_/2-40}' y='{sy+sh-12}' width='80' height='4' rx='2' fill='{INK}' fill-opacity='.22'/>")

    # what was picked, and where it went
    targets = [246, 328, 355, 440]
    for j, (i, ty) in enumerate(zip(picks, targets)):
        y0 = rows_y[i]
        b.append(f"<g class='pick k{j} anim'><path d='M{x+w+6} {y0} C{x+w+34} {y0} {fx-30} {ty} {fx-6} {ty}' fill='none' "
                 f"stroke='{p}' stroke-opacity='.5' stroke-width='1.6' stroke-dasharray='3 4'/>"
                 f"<circle cx='{fx-6}' cy='{ty}' r='3' fill='{p}' fill-opacity='.8'/></g>")
    return agent_hero(card=CARD, eyebrow_fill=PAPER, label="FAMILY", name=["O’Connor", "Command Center"], name_size=70,
                      subtitle=["Turns a household inbox into", "what needs me, and by when."], numeral="04",
                      right="\n".join(b), css=css,
                      title="O'Connor Command Center: turns a household inbox into what needs me, and by when.",
                      desc="On the left, the shared household inbox with every email already read. Four of the emails are picked out and "
                           "become items on a phone: two late, three due this week; next up, return the field trip form; a to-do list "
                           "with checkboxes; things worth knowing; and what my partner already handled. All items are invented.")


# ---------------------------------------------------------------- stats

def stats(theme):
    return stat_strip(theme, [
        ("39", None, ["commits on day one,", "11am to 11pm"]),
        ("9", None, ["sources on one screen,", "2 of them inboxes"]),
        ("15", None, ["fields Claude fills in", "for every item"]),
        ("3", None, ["state files, each with", "exactly one writer"]),
        ("0", None, ["emails sent, filed", "or marked read"]),
    ], title="The Command Center at a glance",
        desc="39 commits on the first day, 11am to 11pm. 9 sources on one screen, 2 of them inboxes. 15 fields Claude fills in "
             "for every item. 3 state files, each with exactly one writer. 0 emails sent, filed or marked read.")


# ---------------------------------------------------------------- one run

STATIONS = [
    ("Schedule", ["Twice an hour,", "off the hour"], False),
    ("Find new mail", ["3 searches over", "2 inboxes; sorted", "mail is skipped"], False),
    ("Sort", ["6 emails a call,", "3 calls at once,", "15 fields each"], True),
    ("Second look", ["Closes a to-do only", "on evidence; merges", "repeats"], True),
    ("Save", ["Rewritten only if", "something changed"], False),
    ("Refresh the rest", ["Calendars, Drive,", "sheets, lunch menu.", "No AI."], False),
    ("Share", ["Household Drive:", "editor access for", "me, no email"], False),
]


def run(theme):
    t = THEMES[theme]
    ink, acc = t["ink"], accent(theme)
    W, H = 1200, 630
    ty = 336
    xs = [110 + i * (980 / 6) for i in range(7)]
    bx0, bx1 = xs[2] - 96, xs[3] + 96
    by0, by1 = 252, 528
    b = []
    b.append(text(64, 64, "ONE RUN, START TO FINISH", size=15, weight=700, fill=RED, ls=2.4))
    b.append(f"<text x='62' y='114' font-size='38' font-weight='600' fill='{ink}' letter-spacing='-1'>Mail in, a board out."
             f"<tspan fill='{t['muted']}'> Claude only wakes for new mail.</tspan></text>")
    # Claude's sealed room
    b.append(f"<rect x='{bx0}' y='{by0}' width='{bx1-bx0}' height='{by1-by0}' rx='22' fill='{RED}' fill-opacity='.05' stroke='{RED}' stroke-opacity='.4' stroke-width='1.5'/>")
    b.append(text(bx0 + 20, by0 + 32, "CLAUDE CODE, HEADLESS", size=12.5, weight=700, fill=RED, ls=1.6))
    b.append(lines(bx0 + 20, by1 - 50, ["No tools, no connectors, no settings,", "no memory. On my Claude subscription."],
                   size=14, lh=20, weight=500, fill=t["soft"]))
    b.append(f"<line x1='{bx0+20}' y1='{by1-76}' x2='{bx1-20}' y2='{by1-76}' stroke='{RED}' stroke-opacity='.2'/>")
    # the idle run's bypass
    i1, i5 = xs[1], xs[5]
    by, r = 200, 26
    bypass = f"M{i1} {ty} V{by+r} Q{i1} {by} {i1+r} {by} H{i5-r} Q{i5} {by} {i5} {by+r} V{ty}"
    b.append(f"<path d='{bypass}' fill='none' stroke='{ink}' stroke-opacity='.4' stroke-width='3' stroke-dasharray='7 7' stroke-linecap='round'/>")
    peak = by
    lbl = "No new mail: Claude never starts"
    pw = 318
    b.append(f"<rect x='{(i1+i5)/2-pw/2}' y='{peak-19}' width='{pw}' height='38' rx='19' fill='{t['bg']}' stroke='{ink}' stroke-opacity='.25'/>")
    b.append(text((i1 + i5) / 2, peak + 5.5, lbl, size=16, weight=600, fill=ink, anchor="middle"))
    # the line
    b.append(f"<line x1='{xs[0]}' y1='{ty}' x2='{xs[-1]}' y2='{ty}' stroke='{acc}' stroke-width='7' stroke-linecap='round'/>")
    b.append(f"<line x1='{bx0}' y1='{ty}' x2='{bx1}' y2='{ty}' stroke='{RED}' stroke-width='7'/>")
    # the schema check, the only way out of the room
    b.append(f"<circle cx='{bx1}' cy='{ty}' r='17' fill='{t['bg']}'/>")
    b.append(check_icon(bx1, ty, 14, ring=RED, tick=PAPER))
    for x, (name, body, ai) in zip(xs, STATIONS):
        col = RED if ai else acc
        b.append(f"<circle cx='{x}' cy='{ty}' r='14' fill='{t['bg']}' stroke='{col}' stroke-width='5'/>")
        if ai:
            b.append(f"<circle cx='{x}' cy='{ty}' r='5' fill='{RED}'/>")
        b.append(text(x, ty + 46, name, size=17, weight=600, fill=ink, anchor="middle", ls=-.2))
        b.append(lines(x, ty + 70, body, size=14.5, lh=20, weight=500, fill=t["soft"], anchor="middle"))
    # legend
    fy = H - 34
    lx = 64
    b.append(f"<circle cx='{lx+8}' cy='{fy-5}' r='8' fill='{t['bg']}' stroke='{RED}' stroke-width='4'/><circle cx='{lx+8}' cy='{fy-5}' r='3' fill='{RED}'/>")
    b.append(text(lx + 26, fy, "Claude", size=15, weight=500, fill=t["muted"]))
    lx = 172
    b.append(f"<circle cx='{lx+8}' cy='{fy-5}' r='8' fill='{t['bg']}' stroke='{acc}' stroke-width='4'/>")
    b.append(text(lx + 26, fy, "Plain code, no AI", size=15, weight=500, fill=t["muted"]))
    lx = 366
    b.append(check_icon(lx + 8, fy - 5, 9, ring=RED, tick=PAPER))
    b.append(text(lx + 26, fy, "Every answer checked against a schema before it is used", size=15, weight=500, fill=t["muted"]))
    b.append(f"<line x1='{W-300}' y1='{fy-5}' x2='{W-262}' y2='{fy-5}' stroke='{ink}' stroke-opacity='.45' stroke-width='3' stroke-dasharray='6 5'/>")
    b.append(text(W - 252, fy, "An idle run, no new mail", size=15, weight=500, fill=t["muted"]))
    # two runs on a loop: one with mail, through the room; one without, around it
    T = 13.0
    k, anim, window, travel = anim_kit(T)
    main = f"M{xs[0]} {ty} H{xs[-1]}"
    full = xs[-1] - xs[0]
    m0, m1 = 0.4, 6.4
    inside0 = m0 + (m1 - m0) * (bx0 - xs[0]) / full
    inside1 = m0 + (m1 - m0) * (bx1 - xs[0]) / full
    lit = ["<g class='lit'>"]
    lit.append(f"<rect x='{bx0}' y='{by0}' width='{bx1-bx0}' height='{by1-by0}' rx='22' fill='none' stroke='{RED}' stroke-width='2.5' opacity='0'>"
               + window(inside0, inside1 + .3) + "</rect>")
    lit.append(f"<circle r='9' fill='{ink}' stroke='{t['bg']}' stroke-width='3' opacity='0'>{travel(main, m0, m1)}{window(m0, m1 + .3)}</circle>")
    i0, i1t = 7.0, 12.2
    lit.append(f"<circle r='9' fill='{t['bg']}' stroke='{ink}' stroke-width='3' opacity='0'>"
               f"{travel(f'M{xs[0]} {ty} H{xs[1]} V{by+r} Q{xs[1]} {by} {xs[1]+r} {by} H{xs[5]-r} Q{xs[5]} {by} {xs[5]} {by+r} V{ty} H{xs[-1]}', i0, i1t)}{window(i0, i1t + .3)}</circle>")
    lit.append("</g>")
    b.append("\n".join(lit))
    return svg(W, H, "\n".join(b), css="@media (prefers-reduced-motion: reduce){.lit{display:none}}",
               title="One run, start to finish: mail in, a board out, and Claude only wakes for new mail",
               desc="Seven stations on a line. Schedule: twice an hour, off the hour. Find new mail: three searches over two inboxes, "
                    "skipping mail already sorted. Then, inside a sealed box marked Claude Code, headless, with no tools, connectors, "
                    "settings or memory, on my Claude subscription: Sort, six emails a call, three calls at once, fifteen fields each; "
                    "and Second look, which closes a to-do only on evidence and merges repeats. Every answer leaves the box through a "
                    "schema check. Then plain code: Save, rewritten only if something changed; Refresh the rest, calendars, Drive, "
                    "sheets and the lunch menu, no AI; Share, editor access for me on the household Drive, no email. A dashed bypass "
                    "from Find new mail to Refresh the rest: no new mail, Claude never starts.")


# ---------------------------------------------------------------- one writer per file

WRITERS = [
    ("The scheduled job", ["Sorted mail, the items", "and the second look"], "inbox.json", ["sorted mail and items"]),
    ("A refresh", ["The job’s, or my Refresh link:", "calendars, Drive, sheets"], "live.json", ["calendars, Drive, lunch"]),
    ("My taps", ["Done, dismiss, hide, added", "to calendar, upkeep ticks"], "marks.json", ["everything I tapped"]),
]


def doc_icon(x, y, *, stroke, fill):
    return (f"<path d='M{x} {y} h17 l9 9 v25 a3 3 0 0 1 -3 3 h-20 a3 3 0 0 1 -3 -3 v-31 a3 3 0 0 1 3 -3 z' "
            f"transform='translate(-3 0)' fill='{fill}' stroke='{stroke}' stroke-width='1.6' stroke-linejoin='round'/>"
            f"<path d='M{x+14} {y} v9 h9' fill='none' stroke='{stroke}' stroke-width='1.6' stroke-linejoin='round'/>")


def writers(theme):
    t = THEMES[theme]
    ink, acc = t["ink"], accent(theme)
    W, H = 1200, 640
    b = ["<defs><marker id='ah' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'>"
         f"<path d='M0 0 L10 5 L0 10 z' fill='{acc}'/></marker>"
         "<marker id='ah2' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'>"
         f"<path d='M0 0 L10 5 L0 10 z' fill='{ink}' fill-opacity='.5'/></marker></defs>"]
    b.append(text(64, 64, "ONE WRITER PER FILE", size=15, weight=700, fill=RED, ls=2.4))
    b.append(f"<text x='62' y='114' font-size='38' font-weight='600' fill='{ink}' letter-spacing='-1'>Three files, one writer each."
             f"<tspan fill='{t['muted']}'> Nothing overwrites another’s work.</tspan></text>")
    centers = [236, 360, 484]
    wx, ww, wh = 64, 300, 100
    sx, sw, sy0, sy1 = 470, 268, 164, 560
    fx, fw, fh = sx + 22, sw - 44, 88
    # the store
    b.append(f"<rect x='{sx}' y='{sy0}' width='{sw}' height='{sy1-sy0}' rx='24' fill='{t['ghost']}' stroke='{ink}' stroke-opacity='.22' stroke-dasharray='5 6'/>")
    b.append(text(sx + sw / 2, sy0 + 26, "PRIVATE BLOB STORE", size=12, weight=700, fill=t["muted"], ls=1.8, anchor="middle"))
    # the board
    bx, bw, by0, by1 = 868, 268, 186, 534
    for i, (who, body, fname, fbody) in enumerate(WRITERS):
        cy = centers[i]
        # writer
        b.append(f"<rect x='{wx}' y='{cy-wh/2}' width='{ww}' height='{wh}' rx='16' fill='{t['panel']}' stroke='{ink}' stroke-opacity='.12'/>")
        b.append(text(wx + 20, cy - 14, who, size=19, weight=600, fill=ink, ls=-.2))
        b.append(lines(wx + 20, cy + 10, body, size=14.5, lh=20, weight=500, fill=t["soft"]))
        # file
        b.append(f"<rect x='{fx}' y='{cy-fh/2}' width='{fw}' height='{fh}' rx='14' fill='{t['panel']}' stroke='{acc}' stroke-opacity='.55' stroke-width='1.5'/>")
        b.append(doc_icon(fx + 22, cy - 18, stroke=acc, fill=t["panel"]))
        b.append(text(fx + 62, cy - 3, fname, size=18, weight=600, fill=ink, ls=-.2))
        b.append(text(fx + 62, cy + 19, fbody[0], size=14, weight=500, fill=t["muted"]))
        # one writer, one file
        b.append(f"<line x1='{wx+ww+4}' y1='{cy}' x2='{fx-6}' y2='{cy}' stroke='{acc}' stroke-width='3' marker-end='url(#ah)'/>")
        # the board reads every file
        b.append(f"<path d='M{fx+fw+4} {cy} C{fx+fw+60} {cy} {bx-60} {(by0+by1)/2} {bx-8} {(by0+by1)/2}' fill='none' stroke='{ink}' stroke-opacity='.3' stroke-width='1.6' marker-end='url(#ah2)'/>")
    # never: the job does not touch my taps
    nx0, ny0, nx1, ny1 = wx + ww + 4, centers[0] + 22, fx - 6, centers[2] - 26
    b.append(f"<line x1='{nx0}' y1='{ny0}' x2='{nx1}' y2='{ny1}' stroke='{ink}' stroke-opacity='.28' stroke-width='2' stroke-dasharray='4 5'/>")
    mx, my = nx0 + (nx1 - nx0) * .34, ny0 + (ny1 - ny0) * .34
    b.append(f"<circle cx='{mx}' cy='{my}' r='11' fill='{t['bg']}' stroke='{RED}' stroke-width='2'/>"
             f"<path d='M{mx-4.5} {my-4.5} L{mx+4.5} {my+4.5} M{mx+4.5} {my-4.5} L{mx-4.5} {my+4.5}' stroke='{RED}' stroke-width='2.2' stroke-linecap='round'/>")
    # the board, drawn as a small screen
    b.append(f"<rect x='{bx}' y='{by0}' width='{bw}' height='{by1-by0}' rx='22' fill='{t['panel']}' stroke='{ink}' stroke-opacity='.14'/>")
    b.append(text(bx + 24, by0 + 44, "The board", size=24, weight=600, fill=ink, ls=-.4))
    b.append(lines(bx + 24, by0 + 74, ["Reads all three files", "on every page load"], size=15, lh=21, weight=500, fill=t["soft"]))
    gy = by0 + 128
    for j, (wbar, col) in enumerate([(150, RED), (190, RED), (120, acc), (170, acc), (140, t["muted"])]):
        yy = gy + j * 36
        b.append(f"<circle cx='{bx+30}' cy='{yy}' r='4' fill='{col}'/>")
        b.append(f"<rect x='{bx+44}' y='{yy-4}' width='{wbar}' height='8' rx='4' fill='{ink}' fill-opacity='.16'/>")
        if j < 2:
            b.append(f"<rect x='{bx+bw-38}' y='{yy-7}' width='14' height='14' rx='3' fill='none' stroke='{ink}' stroke-opacity='.4' stroke-width='1.4'/>")
    # footnote
    b.append(text(64, H - 34, "Each file is rewritten whole, by its one writer. The scheduled job never touches what I tapped, and an idle run rewrites nothing.",
                  size=15.5, weight=500, fill=t["muted"]))
    # pulses: each writer in turn, then the board reads
    T = 7.0
    k, anim, window, travel = anim_kit(T)
    lit = ["<g class='lit'>"]
    for i, cy in enumerate(centers):
        t0 = 0.4 + i * 1.0
        path = f"M{wx+ww+4} {cy} H{fx-8}"
        lit.append(f"<circle r='6' fill='{acc}' opacity='0'>{travel(path, t0, t0 + .7)}{window(t0, t0 + .8, .1)}</circle>")
        lit.append(f"<rect x='{fx}' y='{cy-fh/2}' width='{fw}' height='{fh}' rx='14' fill='none' stroke='{acc}' stroke-width='3' opacity='0'>"
                   + window(t0 + .65, 6.2) + "</rect>")
        rp = f"M{fx+fw+4} {cy} C{fx+fw+60} {cy} {bx-60} {(by0+by1)/2} {bx-8} {(by0+by1)/2}"
        lit.append(f"<circle r='5' fill='{ink}' opacity='0'>{travel(rp, 3.8, 4.8)}{window(3.8, 4.9, .1)}</circle>")
    lit.append(f"<rect x='{bx}' y='{by0}' width='{bw}' height='{by1-by0}' rx='22' fill='none' stroke='{ink}' stroke-width='2.5' opacity='0'>"
               + window(4.7, 6.2) + "</rect>")
    lit.append("</g>")
    b.append("\n".join(lit))
    return svg(W, H, "\n".join(b), css="@media (prefers-reduced-motion: reduce){.lit{display:none}}",
               title="One writer per file: three files, one writer each, so nothing overwrites another's work",
               desc="Three writers on the left, each with one arrow to its own file in a private blob store. The scheduled job writes "
                    "inbox.json, the sorted mail and items. A refresh, the job's or my Refresh link, writes live.json: calendars, "
                    "Drive and lunch. My taps write marks.json: done, dismiss, hide, added to calendar, upkeep ticks. A crossed-out "
                    "line shows the scheduled job never writes what I tapped. The board reads all three files on every page load.")


# ---------------------------------------------------------------- email to board

EMAIL = [  # (line in the email, kind, item title, item detail, destination)
    ("Field trip forms are due Thursday.", "DEADLINE", "Return the field trip form", "Thu", "todo"),
    ("Top up any lunch balance under $5.", "PAYMENT", "Top up the lunch balance", "urgent", "todo"),
    ("Early dismissal Wednesday, 12:30.", "EVENT", "Early dismissal", "Wed 12:30", "know"),
    ("The book fair opens next week.", "NEWS", "Book fair next week", "", "know"),
    ("Shop our spirit wear store.", "NOISE", "Not relevant: a promotion", "dropped", "drop"),
]


def sorting(theme):
    t = THEMES[theme]
    ink, acc = t["ink"], accent(theme)
    W, H = 1200, 720
    kind_col = {"todo": RED, "know": acc, "drop": t["muted"]}
    b = []
    b.append(text(64, 64, "FROM EMAIL TO BOARD", size=15, weight=700, fill=RED, ls=2.4))
    b.append(f"<text x='62' y='114' font-size='38' font-weight='600' fill='{ink}' letter-spacing='-1'>One newsletter, four items."
             f"<tspan fill='{t['muted']}'> Each lands where it belongs.</tspan></text>")
    ex, ew = 64, 308
    ix, iw = 436, 344
    bx, bw = 846, 290
    top = 182
    for x, label in [(ex, "ONE EMAIL"), (ix, "ITEMS, AS CLAUDE WRITES THEM"), (bx, "THE BOARD")]:
        b.append(text(x, top - 18, label, size=12.5, weight=700, fill=t["muted"], ls=1.8))
    # the email
    b.append(f"<rect x='{ex}' y='{top}' width='{ew}' height='446' rx='18' fill='{t['panel']}' stroke='{ink}' stroke-opacity='.12'/>")
    b.append(text(ex + 22, top + 34, "From: the school office", size=13.5, weight=500, fill=t["muted"]))
    b.append(text(ex + 22, top + 60, "This week at school", size=19, weight=600, fill=ink, ls=-.2))
    b.append(f"<line x1='{ex+22}' y1='{top+78}' x2='{ex+ew-22}' y2='{top+78}' stroke='{ink}' stroke-opacity='.1'/>")
    rows = [top + 128 + i * 64 for i in range(len(EMAIL))]
    for (line, kind, title, detail, dest), ry in zip(EMAIL, rows):
        col = kind_col[dest]
        tw = len(line) * 7.35
        b.append(f"<rect x='{ex+18}' y='{ry-17}' width='{tw+10}' height='25' rx='5' fill='{col}' fill-opacity='{.07 if dest == 'drop' else .13}'/>")
        b.append(text(ex + 23, ry, line, size=15, weight=500, fill=t["soft"] if dest != "drop" else t["muted"]))
    b.append(f"<rect x='{ex+22}' y='{top+410}' width='120' height='6' rx='3' fill='{ink}' fill-opacity='.12'/>")
    # Claude in the gap
    gx = (ex + ew + ix) / 2
    b.append(f"<rect x='{gx-27}' y='{top+60}' width='54' height='22' rx='11' fill='{RED}'/>")
    b.append(text(gx, top + 75.5, "CLAUDE", size=10.5, weight=700, fill=PAPER, anchor="middle", ls=1.2))
    # items
    for (line, kind, title, detail, dest), ry in zip(EMAIL, rows):
        col = kind_col[dest]
        cy = ry - 5
        b.append(f"<line x1='{ex+ew+6}' y1='{cy}' x2='{ix-8}' y2='{cy}' stroke='{col}' stroke-opacity='{.35 if dest == 'drop' else .7}' stroke-width='2' "
                 + ("stroke-dasharray='4 5'" if dest == "drop" else "") + "/>")
        b.append(f"<polygon points='{ix-4},{cy} {ix-12},{cy-5} {ix-12},{cy+5}' fill='{col}' fill-opacity='{.4 if dest == 'drop' else .8}'/>")
        op = " opacity='.55'" if dest == "drop" else ""
        b.append(f"<g{op}><rect x='{ix}' y='{cy-24}' width='{iw}' height='48' rx='12' fill='{t['panel']}' stroke='{col}' stroke-opacity='.5' stroke-width='1.5'/>")
        pw = len(kind) * 7.6 + 14
        b.append(f"<rect x='{ix+12}' y='{cy-10}' width='{pw}' height='20' rx='10' fill='{col}' fill-opacity='{.12 if dest == 'drop' else .14}'/>")
        b.append(text(ix + 12 + pw / 2, cy + 4, kind, size=10, weight=700, fill=col, anchor="middle", ls=1))
        b.append(text(ix + 22 + pw, cy + 5.5, title, size=14.5, weight=600 if dest != "drop" else 500, fill=ink if dest != "drop" else t["muted"]))
        if detail:
            b.append(text(ix + iw - 14, cy + 5, detail, size=13, weight=600 if detail == "urgent" else 500,
                          fill=RED if detail == "urgent" else t["muted"], anchor="end"))
        b.append("</g>")
    # the board
    b.append(f"<rect x='{bx}' y='{top}' width='{bw}' height='446' rx='18' fill='{t['panel']}' stroke='{ink}' stroke-opacity='.12'/>")
    L, R = bx + 20, bx + bw - 20
    b.append(text(L, top + 36, "To do", size=18, weight=600, fill=ink))
    tabs = ["Late", "This week", "Later", "No date"]
    tx = L
    for tab in tabs:
        tw = len(tab) * 7.2 + 18
        on = tab == "This week"
        b.append(f"<rect x='{tx}' y='{top+50}' width='{tw}' height='24' rx='12' fill='{ink if on else 'none'}' fill-opacity='{.9 if on else 0}' stroke='{ink}' stroke-opacity='{0 if on else .2}'/>")
        b.append(text(tx + tw / 2, top + 66.5, tab, size=12.5, weight=600, fill=t["bg"] if on else t["muted"], anchor="middle"))
        tx += tw + 6
    slots = {}
    def brow(yy, title, when, *, col, box=True, hot=False):
        s = f"<circle cx='{L+4}' cy='{yy-5}' r='4' fill='{col}'/>" + text(L + 16, yy, title, size=14.5, weight=500, fill=ink)
        s += text(R - (24 if box else 0), yy, when, size=12.5, weight=600 if hot else 500, fill=RED if hot else t["muted"], anchor="end")
        if box:
            s += f"<rect x='{R-13}' y='{yy-12}' width='13' height='13' rx='3' fill='none' stroke='{ink}' stroke-opacity='.45' stroke-width='1.4'/>"
        return s
    b.append(brow(top + 108, "Top up the lunch balance", "now", col=RED, hot=True)); slots[1] = top + 103
    b.append(brow(top + 140, "Return the field trip form", "Thu", col=RED)); slots[0] = top + 135
    b.append(f"<line x1='{L}' y1='{top+170}' x2='{R}' y2='{top+170}' stroke='{ink}' stroke-opacity='.1'/>")
    b.append(text(L, top + 204, "Worth knowing", size=18, weight=600, fill=ink))
    b.append(brow(top + 238, "Early dismissal", "Wed 12:30", col=acc, box=False)); slots[2] = top + 233
    b.append(brow(top + 270, "Book fair", "next week", col=acc, box=False)); slots[3] = top + 265
    b.append(f"<line x1='{L}' y1='{top+300}' x2='{R}' y2='{top+300}' stroke='{ink}' stroke-opacity='.1'/>")
    b.append(text(L, top + 334, "My partner handled", size=18, weight=600, fill=ink))
    b.append(f"<g opacity='.8'>{check_icon(L+6, top+363, 7, ring=acc, tick=PAPER)}"
             f"{text(L+22, top+368, 'Done: field trip form returned', size=14.5, weight=500, fill=t['muted'])}</g>")
    b.append(lines(L, top + 398, ["Closed by the second look, days later:", "a sent reply in the thread showed it."],
                   size=13, lh=18, weight=500, fill=t["muted"]))
    # item to board
    for j, ((line, kind, title, detail, dest), ry) in enumerate(zip(EMAIL, rows)):
        cy = ry - 5
        if dest == "drop":
            continue
        col = kind_col[dest]
        sy = slots[j]
        x0, x1 = ix + iw + 6, bx - 8
        b.append(f"<path d='M{x0} {cy} C{x0+44} {cy} {x1-44} {sy} {x1} {sy}' fill='none' stroke='{col}' stroke-opacity='.7' stroke-width='2'/>")
        b.append(f"<polygon points='{bx-2},{sy} {bx-10},{sy-5} {bx-10},{sy+5}' fill='{col}' fill-opacity='.85'/>")
    # the later closure, inside the board
    b.append(f"<path d='M{R+5} {top+142} C{R+15} {top+150} {R+15} {top+352} {R+5} {top+358}' fill='none' stroke='{acc}' stroke-opacity='.75' stroke-width='1.6' stroke-dasharray='3 4'/>")
    b.append(f"<polygon points='{R+2},{top+359} {R+11},{top+352} {R+9},{top+363}' fill='{acc}'/>")
    # footnote
    b.append(lines(64, H - 52, ["The four to-do kinds (action, payment, reply, deadline) go to To do, sorted Late, This week, Later or No date.",
                                "Events and news go to Worth knowing. Confirmations, and to-dos closed on evidence, go to My partner handled."],
                   size=15, lh=22, weight=500, fill=t["muted"]))
    return svg(W, H, "\n".join(b),
               title="From email to board: one newsletter, four items, each where it belongs",
               desc="An invented school newsletter, This week at school, with five lines. Claude turns four of them into items: a "
                    "deadline, return the field trip form, due Thursday; a payment, top up the lunch balance, urgent; an event, early "
                    "dismissal Wednesday at 12:30; and news, the book fair next week. The fifth line, a store promotion, is dropped as "
                    "noise. On the board, the two to-dos sit under To do, This week; the event and the news under Worth knowing. Days "
                    "later, a sent reply in the thread shows the form went in, and the second look moves it to My partner handled.")


if __name__ == "__main__":
    out = pathlib.Path(OUT)
    write(out / "hero.svg", hero())
    for th in ("light", "dark"):
        write(out / f"stats-{th}.svg", stats(th))
        write(out / f"run-{th}.svg", run(th))
        write(out / f"writers-{th}.svg", writers(th))
        write(out / f"sorting-{th}.svg", sorting(th))
    print("wrote", sorted(p.name for p in out.glob("*.svg")))
