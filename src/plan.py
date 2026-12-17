import json, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/user/apt'

def V(i, t, s=None):
    d = {"id": i, "t": t}
    if s: d["s"] = s
    return d
def R(t, u): return {"t": t, "u": u}
def X(t): return {"t": t}
def D(ph, top, v, r, x, note="", q=0):
    d = {"ph": ph, "top": top, "v": v, "r": r, "x": x, "note": note}
    if q: d["q"] = 1
    return d

PHASES = ["Numerical ability", "Reasoning ability", "Verbal ability", "Mocks and test day"]
IB = "https://www.indiabix.com/"
IA = IB + "aptitude/"
IR = IB + "verbal-reasoning/"
IV = IB + "verbal-ability/"
PI = "https://prepinsta.com/tcs-nqt/"
PA = PI + "placement-papers/aptitude-questions/"
PL = PI + "logical-ability/"
PV = PI + "placement-papers/english-verbal/"
CR = "CareerRide: "
PRAC10 = "Do 10 questions on the practice page. Timer on: about 1 minute per question. Mark the ones you got wrong."

C = []
# ---------------- Phase 0: Numerical ability
P = 0
C += [
 D(P, "Know the test, then number system",
   [V("vsBpWgNYjtQ", CR + "Problems on numbers (watch at 1.5x, stop once you get the method)")],
   [R("GfG: TCS NQT pattern and syllabus (updated 2026)", "https://www.geeksforgeeks.org/competitive-exam-experiences/tcs-nqt-exam-preparation-and-guide/"),
    R("IndiaBix: Numbers practice", IA + "numbers/")],
   [X("Write the test map on page 1 of a notebook called Formula Sheet: Verbal 25 Q in 25 min, Reasoning 20 Q in 25 min, Numerical 20 Q in 25 min, then Advanced.")],
   "No negative marking in TCS NQT. So never leave a question blank: guess and move on."),
 D(P, "HCF and LCM",
   [V("xyyejJYeILM", CR + "HCF and LCM (70 min, watch at 1.5x)")],
   [R("IndiaBix: HCF and LCM practice", IA + "problems-on-hcf-and-lcm/")],
   [X(PRAC10), X("Formula Sheet: HCF x LCM = product of 2 numbers. Write the 'bells ring together' trick.")]),
 D(P, "Fractions, decimals and fast calculation",
   [V("tnc9ojITRg4", CR + "Fractions and decimals (46 min, watch at 1.5x)")],
   [R("IndiaBix: Simplification practice", IA + "simplification/"),
    R("IndiaBix: Decimal fraction practice", IA + "decimal-fraction/")],
   [X(PRAC10), X("Learn by heart: squares up to 30 and fraction-to-percent (1/8 = 12.5%, 1/6 = 16.66%, up to 1/12).")]),
 D(P, "Percentages",
   [V("RWdNhJWwzSs", CR + "Percentage (52 min, watch at 1.5x)")],
   [R("IndiaBix: Percentage practice", IA + "percentage/")],
   [X(PRAC10), X("Formula Sheet: successive change a and b gives a + b + ab/100.")],
   "Percent is the base of profit, interest and data questions. Spend a little extra here."),
 D(P, "Profit, loss and discount",
   [V("T2odvmxqi1I", CR + "Profit and loss (54 min, watch at 1.5x)")],
   [R("PrepInsta: TCS NQT profit and loss", PA + "profit-loss/"),
    R("IndiaBix: Profit and loss practice", IA + "profit-and-loss/")],
   [X(PRAC10)]),
 D(P, "Ratio, proportion and partnership",
   [V("jfoJBivWlnQ", CR + "Ratio and proportion (58 min, watch at 1.5x)")],
   [R("IndiaBix: Ratio and proportion practice", IA + "ratio-and-proportion/"),
    R("IndiaBix: Partnership practice", IA + "partnership/")],
   [X(PRAC10), X("Partnership in one line: profit is shared in the ratio of money x time.")]),
 D(P, "Mixtures and alligation",
   [V("OKSJDDAyqP0", CR + "Mixture and alligation (61 min, watch at 1.5x)")],
   [R("PrepInsta: TCS NQT alligations and mixtures", PA + "allegations-and-mixtures/"),
    R("IndiaBix: Alligation practice", IA + "alligation-or-mixture/")],
   [X(PRAC10), X("Draw the alligation cross on your Formula Sheet.")]),
 D(P, "Averages",
   [V("rhSxQ4ieAYc", CR + "Averages (51 min, watch at 1.5x)")],
   [R("PrepInsta: TCS NQT averages", PA + "averages/"),
    R("IndiaBix: Average practice", IA + "average/")],
   [X(PRAC10)]),
 D(P, "Problems on ages",
   [V("tJHl73PBnwY", CR + "Problems on ages (27 min)")],
   [R("PrepInsta: TCS NQT problems on ages", PA + "problem-on-ages/"),
    R("IndiaBix: Ages practice", IA + "problems-on-ages/")],
   [X(PRAC10)],
   "Short video today. Use the extra time to redo 5 wrong questions from this week."),
 D(P, "Time and work, pipes and cisterns",
   [V("KE7tQf9spPg", CR + "Time and work (43 min, watch at 1.5x)")],
   [R("PrepInsta: TCS NQT work and time", PA + "work-and-time/"),
    R("IndiaBix: Pipes and cistern practice", IA + "pipes-and-cistern/")],
   [X(PRAC10), X("Formula Sheet: the LCM method (total work = LCM of days). Pipes are the same idea, a leak is negative work.")]),
 D(P, "Speed, distance, trains and boats",
   [V("jzNxXm5twx4", CR + "Speed, distance and time (42 min, watch at 1.5x)")],
   [R("PrepInsta: TCS NQT time, speed and distance", PA + "time-speed-distance/"),
    R("IndiaBix: Problems on trains practice", IA + "problems-on-trains/"),
    R("IndiaBix: Boats and streams practice", IA + "boats-and-streams/")],
   [X(PRAC10), X("Formula Sheet: km/h to m/s is x 5/18. Train crossing a pole uses its own length, a platform adds both lengths.")]),
 D(P, "Simple and compound interest",
   [V("jvRq87ZWzIk", CR + "Simple interest (watch at 1.5x)"),
    V("PbUZnzncmR4", CR + "Compound interest (watch the first half at 1.5x)")],
   [R("IndiaBix: Simple interest practice", IA + "simple-interest/"),
    R("IndiaBix: Compound interest practice", IA + "compound-interest/")],
   [X(PRAC10)]),
 D(P, "Permutations and combinations",
   [V("ETiRE7N7pEI", CR + "Permutation and combination (watch at 1.5x)")],
   [R("PrepInsta: TCS NQT permutations and combinations quiz", PA + "permutation-and-combinations/quiz-1/"),
    R("IndiaBix: Permutation and combination practice", IA + "permutation-and-combination/")],
   [X(PRAC10), X("Ask yourself on every question: does order matter? Yes means nPr, no means nCr.")],
   "TCS likes P and C and probability. Two days on them is worth it."),
 D(P, "Probability",
   [V("ximxxERGSUc", CR + "Probability (68 min, watch at 1.5x)")],
   [R("IndiaBix: Probability practice", IA + "probability/")],
   [X(PRAC10), X("Formula Sheet: cards (52, 4 suits, 12 face cards), 2 dice give 36 outcomes, coins give 2 to the power n.")]),
 D(P, "Series and progressions",
   [V("G-gqX4Oo9PA", CR + "Arithmetic progression (58 min, watch at 1.5x)")],
   [R("PrepInsta: TCS NQT series and progressions quiz", PA + "series-and-progressions/quiz-2/"),
    R("IndiaBix: Odd man out and series", IA + "odd-man-out-and-series/")],
   [X(PRAC10), X("Formula Sheet: nth term and sum for AP. Add GP: a times r to the power n-1.")]),
 D(P, "Geometry and mensuration",
   [V("xwqUyOT-cmU", CR + "Area and perimeter (53 min, watch at 1.5x)")],
   [R("IndiaBix: Area practice", IA + "area/"),
    R("IndiaBix: Volume and surface area practice", IA + "volume-and-surface-area/")],
   [X(PRAC10), X("Formula Sheet: area of triangle, circle, rectangle, and volume of cube, cylinder, cone, sphere.")]),
 D(P, "Clocks and calendars",
   [V("edEvlh0tqzk", CR + "Clocks (watch at 1.5x)"),
    V("oxc4G14nyUY", CR + "Calendar (watch at 1.5x)")],
   [R("IndiaBix: Clock practice", IA + "clock/"),
    R("IndiaBix: Calendar practice", IA + "calendar/")],
   [X(PRAC10), X("Formula Sheet: angle between hands = |30H - 5.5M|. Odd days: a normal year has 1, a leap year has 2.")]),
 D(P, "Data interpretation: pie and bar charts",
   [V("fA8cQW-nmIw", CR + "Pie chart (49 min, watch at 1.5x)"),
    V("LEM2xQEVYGo", CR + "Bar graph (only if time, at 1.5x)")],
   [R("PrepInsta: TCS NQT data interpretation", PI + "data-interpretation-questions/"),
    R("IndiaBix: Bar charts practice", IB + "data-interpretation/bar-charts/")],
   [X("Solve 1 full chart set (5 questions). Round numbers smartly: you need the closest option, not the exact value.")]),
 D(P, "Statistics, then a numerical test",
   [V("6Jrb4wEloCQ", CR + "Statistics: mean, median, mode, variance (watch the first half at 1.5x)")],
   [R("IndiaBix: Online aptitude test", IB + "online-test/aptitude-test/")],
   [X("Take one online aptitude test. Write your score on the Formula Sheet cover. This is your starting score.")],
   "End of the numerical part. Your score here tells you which 3 topics to redo on review days.", q=1),
]
# ---------------- Phase 1: Reasoning ability
P = 1
C += [
 D(P, "Number and letter series",
   [V("gXBuL_FyahE", CR + "Series, tricks and shortcuts (watch at 1.5x)")],
   [R("PrepInsta: TCS NQT letter series", PL + "letter-series/"),
    R("IndiaBix: Series completion practice", IR + "series-completion/")],
   [X(PRAC10), X("Write A=1 to Z=26 and the reverse (Z=1) on your sheet. Learn EJOTY (5, 10, 15, 20, 25).")]),
 D(P, "Coding-decoding and symbols",
   [V("wwN3mJ-b4FY", CR + "Coding and decoding (watch at 1.5x)")],
   [R("PrepInsta: TCS NQT coding-decoding", PL + "coding-decoding/"),
    R("PrepInsta: TCS NQT symbols and notations quiz", PL + "symbols-and-notation/quiz-1/")],
   [X(PRAC10)]),
 D(P, "Blood relations",
   [V("LRdLhfDupMU", CR + "Blood relations (watch at 1.5x)")],
   [R("PrepInsta: TCS NQT blood relation", PL + "blood-relation/"),
    R("IndiaBix: Blood relation practice", IR + "blood-relation-test/")],
   [X(PRAC10), X("Always draw a family tree: + for male, - for female, = for married.")]),
 D(P, "Direction sense",
   [V("x0WkptLF6oE", CR + "Direction sense test (watch at 1.5x)")],
   [R("IndiaBix: Direction sense practice", IR + "direction-sense-test/")],
   [X(PRAC10), X("Draw N, E, S, W at the top of every answer. Right turn from north faces east.")]),
 D(P, "Seating arrangement and puzzles",
   [V("GYe98jwCn7g", CR + "Seating arrangement (watch at 1.5x)")],
   [R("IndiaBix: Seating arrangement practice", IR + "seating-arrangement/")],
   [X("Solve 2 seating sets. In circles, facing the centre means your left is clockwise.")],
   "Seating sets eat time in the real test. If a set looks messy, leave it for the end."),
 D(P, "Syllogism",
   [V("knFLfSr35wU", CR + "Syllogism (watch at 1.5x)")],
   [R("IndiaBix: Syllogism practice", IR + "syllogism/")],
   [X(PRAC10), X("Use Venn circles for every question. Check 'some' and 'all' carefully.")]),
 D(P, "Statements, conclusions and data sufficiency",
   [V("8ZZp9LwXPDI", CR + "Statement and conclusion (watch at 1.5x)")],
   [R("PrepInsta: TCS NQT data sufficiency", PL + "data-sufficiency/"),
    R("IndiaBix: Data sufficiency practice", IR + "data-sufficiency/")],
   [X(PRAC10)],
   "Data sufficiency: you do not solve the question, you only check if the data is enough."),
 D(P, "Visual reasoning and cube folding",
   [V("t7zRboobwAA", CR + "Non verbal analogy (watch at 1.5x)")],
   [R("PrepInsta: TCS NQT visual reasoning", PL + "visual-reasoning/"),
    R("PrepInsta: TCS NQT cube folding and paper cuts", PL + "cube-folding-paper-cuts/")],
   [X("Do 10 picture questions. Look for one change at a time: rotation, count, shading.")]),
 D(P, "Reasoning test",
   [V("QVYto63HRDk", CR + "Puzzle test (optional, only if time)")],
   [R("IndiaBix: Online logical reasoning test", IB + "online-test/logical-reasoning-test/")],
   [X("Take one online reasoning test with a 25 minute timer. Write the score next to your numerical score.")],
   "End of reasoning. Note your 3 weakest reasoning topics.", q=1),
]
# ---------------- Phase 2: Verbal ability
P = 2
C += [
 D(P, "What TCS verbal asks now, and grammar basics",
   [V("oXrt3JlKUs8", CR + "TCS NQT verbal ability: new pattern and roadmap"),
    V("yVpFFZVMymA", CR + "Subject-verb agreement (watch at 1.5x)")],
   [R("PrepInsta: TCS NQT error identification", PV + "error-identification/")],
   [X("Do 10 error-spotting questions. For each wrong one, write the grammar rule in one line.")]),
 D(P, "Sentence completion",
   [V("bmVFWZzRcXY", CR + "TCS NQT sentence completion, practice set 1"),
    V("WWxj0JJN728", CR + "TCS NQT sentence completion, practice set 2 (optional)")],
   [R("PrepInsta: TCS NQT sentence completion", PV + "sentence-completion/"),
    R("IndiaBix: Selecting words practice", IV + "selecting-words/")],
   [X(PRAC10)],
   "Read the whole sentence first. Look for clue words like 'but', 'although', 'because'."),
 D(P, "Passage recall: how it works",
   [V("zmlfxoKhavA", CR + "TCS NQT passage recall explained"),
    V("RMHxSpu_bPA", CR + "Passage recall tips: the CARE method")],
   [R("IndiaBix: Reading comprehension practice", IV + "comprehension/")],
   [X("Read 1 passage for 2 minutes, close it, and write the main idea in 3 lines.")]),
 D(P, "Passage recall practice and email writing",
   [V("DrDormsm4xo", CR + "Passage recall practice set 1"),
    V("qBD5VLplb1k", CR + "TCS NQT email writing guide (in case it appears)")],
   [R("PrepInsta: TCS NQT passage ordering", PV + "passage-ordering/"),
    R("PrepInsta: TCS NQT email writing", PI + "placement-papers/email-writing/")],
   [X("Do 2 passages from the practice set. Then write one short formal email (greeting, purpose, 3 points, closing) in 8 minutes.")]),
 D(P, "Verbal test",
   [],
   [R("IndiaBix: Online verbal ability test", IB + "online-test/verbal-ability-test/")],
   [X("Take one online verbal test with a 25 minute timer. Write the score with the other two.")],
   "End of verbal. Verbal is the quickest section to gain marks, so do not rush it.", q=1),
]
# ---------------- Phase 3: Mocks and test day
P = 3
C += [
 D(P, "Timed numerical round (TCS style)",
   [],
   [R("IndiaBix: Online aptitude test", IB + "online-test/aptitude-test/")],
   [X("20 questions in 25 minutes. Skip anything over 90 seconds and come back. Then redo every wrong one without a timer.")], q=1),
 D(P, "Timed reasoning and verbal rounds",
   [],
   [R("IndiaBix: Online logical reasoning test", IB + "online-test/logical-reasoning-test/"),
    R("IndiaBix: Online verbal ability test", IB + "online-test/verbal-ability-test/")],
   [X("Reasoning: 20 questions in 25 minutes."), X("Verbal: 25 questions in 25 minutes.")],
   "This day runs a bit over 45 minutes. Do it on a free evening.", q=1),
 D(P, "Advanced quant and reasoning",
   [],
   [R("PrepInsta: TCS NQT advanced quantitative questions", PI + "placement-papers/advance/quantitative-aptitude/"),
    R("PrepInsta: TCS NQT advanced reasoning questions", PI + "placement-papers/advance/reasoning-ability/")],
   [X("15 questions in 25 minutes. These are harder. Aim for 8 or more, guess the rest.")],
   "The advanced part decides Digital and Prime. Ninja needs a good foundation score.", q=1),
 D(P, "Full foundation mock",
   [],
   [R("PrepInsta: TCS NQT full mocks", PI + "placement-papers/full-mocks/"),
    R("PrepInsta: TCS NQT previous papers and questions", PI + "tcs-nqt-placement-papers-and-questions/")],
   [X("Sit like the real test: Verbal 25 min, Reasoning 25 min, Numerical 25 min, no breaks, no phone.")],
   "75 minutes. Do it on a weekend morning, the same time your test may be.", q=1),
 D(P, "Fix your weak spots",
   [],
   [R("PrepInsta: TCS NQT coding questions (look only)", PI + "placement-papers/coding-questions/")],
   [X("Pick your 3 weakest topics from all scores. Redo 10 questions each."),
    X("Read 2 TCS coding questions so the coding section is not a surprise. Your DSA plan covers the solving.")], q=1),
 D(P, "Test-day plan and light revision",
   [],
   [],
   [X("Read your full Formula Sheet once, slowly."),
    X("Pack: admit card, photo ID, 2 pens. Check the test time and centre (or system check if online)."),
    X("Sleep early. No new topics today.")],
   "Test day: 1) Easy questions first. 2) Never leave a blank, there is no negative marking. 3) You cannot go back after a section ends, so use every minute. 4) Do not switch tabs or windows, the test can end.", q=1),
]

REV = {
 0: "Redo all the questions you got wrong this week, without the timer.",
 1: "Redo 5 wrong reasoning questions. Draw one family tree and one seating diagram from memory.",
 2: "Redo your wrong verbal questions and read one passage out loud.",
 3: "Look at your scores and redo your weakest topic.",
}
TOTAL = 45
days, ci, n = [], 0, 1
while n <= TOTAL:
    if n % 7 == 0 and n < TOTAL:
        ph = days[-1]["ph"]
        d = D(ph, "Weekly review (light day)", [], [],
              [X(REV[ph]), X("Read your Formula Sheet once.")],
              "Light day. 20 to 30 minutes is enough, but do not skip it.")
    else:
        d = C[ci]; ci += 1
    d = dict(d); d["n"] = n; days.append(d); n += 1
assert ci == len(C), (ci, len(C))
json.dump(days, open(OUT + '/days.json', 'w'), ensure_ascii=False, indent=0)
json.dump(PHASES, open(OUT + '/phases.json', 'w'))
for p in range(len(PHASES)):
    ds = [d["n"] for d in days if d["ph"] == p]
    print(PHASES[p], ds[0], ds[-1], len(ds))
print(len(C), len(days))
