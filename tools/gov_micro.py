"""9708 Chapter 3 (AS) · Government microeconomic intervention.
Built from Puan Zaihan's Chapter 3 handouts: 3.1 reasons, 3.2.1 indirect taxes, 3.2.2 subsidies,
3.2.3 maximum and minimum prices, 3.2.5 direct provision, 3.2.6 buffer stocks, plus the four revision activities."""
import pathlib
import engine
from engine import card
from diagrams import Fig, fig

HERE = pathlib.Path(__file__).parent

# ---------------- diagrams (data space 0..10) ----------------
# market used throughout: D  P = 10 - Q ; S  P = Q ; equilibrium (5, 5)
D = ((1, 9), (9, 1))
S = ((1, 1), (9, 9))

# indirect tax: S + tax  P = Q + 2 -> Q = 4, Pc = 6, Pp = 4
tx = Fig(aria="Specific tax: supply shifts up by the tax, consumer and producer shares of tax revenue, deadweight loss")
tx.poly([(0, 5), (0, 6), (4, 6), (4, 5)], "fa").poly([(0, 4), (0, 5), (4, 5), (4, 4)], "fb").poly([(4, 6), (4, 4), (5, 5)], "fc")
tx.line(*D, "d", "D", off=(4, 14)).line(*S, "s", "S", off=(4, 2)).line((0, 2), (7.5, 9.5), "b", "S + tax", off=(-4, -6), anchor="end")
tx.guide((4, 6), None, "Pc").guide((5, 5), "Q*", "P*").guide((4, 4), "Qt", "Pp").pt((5, 5)).pt((4, 6))
tx.arrow((7.2, 7.4), (7.2, 9.0))
FIG_TAX = fig(tx, caption="Tax revenue = whole rectangle Pc–Pp × Qt. Amber: consumers' share (Pc − P*). Teal: producers' share (P* − Pp). Red triangle: deadweight loss.")

# incidence: inelastic vs elastic demand, tax 3 shifting S (P = Q) to P = Q + 3
iA = Fig(aria="Inelastic demand: consumers bear most of the tax")
iA.poly([(0, 5), (0, 7.25), (4.25, 7.25), (4.25, 5)], "fa").poly([(0, 4.25), (0, 5), (4.25, 5), (4.25, 4.25)], "fb")
iA.line((3.5, 9.5), (6.5, 0.5), "d", "D", off=(4, -2)).line(*S, "s", "S", off=(4, 2)).line((0, 3), (6.5, 9.5), "b", "S+t", off=(-4, -6), anchor="end")
iA.guide((4.25, 7.25), None, "Pc").guide((5, 5), None, "P*").guide((4.25, 4.25), None, "Pp")
iB = Fig(aria="Elastic demand: producers bear most of the tax")
iB.poly([(0, 5), (0, 5.75), (2.75, 5.75), (2.75, 5)], "fa").poly([(0, 2.75), (0, 5), (2.75, 5), (2.75, 2.75)], "fb")
iB.line((0.5, 6.5), (9.5, 3.5), "d", "D", off=(-2, -8), anchor="end").line(*S, "s", "S", off=(4, 2)).line((0, 3), (6.5, 9.5), "b", "S+t", off=(-4, -6), anchor="end")
iB.guide((2.75, 5.75), None, "Pc").guide((5, 5), None, "P*").guide((2.75, 2.75), None, "Pp")
FIG_INC = fig(("Inelastic demand · consumers pay most", iA), ("Elastic demand · producers pay most", iB),
              caption="Same $3 tax. Amber = consumers' burden, teal = producers' burden. The side that is less price-responsive pays more.")

# subsidy: S - s  P = Q - 2 -> Q = 6, Pc = 4, Pp = 6
sb = Fig(aria="Specific subsidy: supply shifts down, government cost and deadweight loss")
sb.poly([(0, 4), (0, 6), (6, 6), (6, 4)], "fa").poly([(5, 5), (6, 6), (6, 4)], "fc")
sb.line(*D, "d", "D", off=(4, 14)).line(*S, "s", "S1", off=(4, 2)).line((2, 0), (10, 8), "gr", "S2 = S1 − s", off=(-2, -8), anchor="end")
sb.guide((6, 6), None, "Pp").guide((5, 5), "Q*", "P*").guide((6, 4), "Qsb", "Pc").pt((5, 5)).pt((6, 4))
FIG_SUB = fig(sb, caption="Amber rectangle (Pp − Pc) × Qsb = government spending. Red triangle = deadweight loss from over-production (Qsb > Q*).")

# maximum price Pc = 3: Qs = 3, Qd = 7, black-market price 7
mx = Fig(aria="Maximum price below equilibrium: shortage, black-market price, deadweight loss")
mx.poly([(3, 7), (3, 3), (5, 5)], "fc")
mx.line(*D, "d", "D", off=(4, 14)).line(*S, "s", "S", off=(4, 2))
mx.path([(0, 3), (9.4, 3)], "b").text((9.4, 3), "Pmax", "t-b", off=(0, -6), anchor="end")
mx.guide((5, 5), "Qe", "Pe").guide((3, 7), "Qs", "Pb").guide((7, 3), "Qd").pt((5, 5)).pt((3, 3), hollow=True).pt((7, 3), hollow=True)
mx.text((5, 3), "shortage", "t-sm", off=(0, 14), anchor="middle")
FIG_MAX = fig(mx, caption="At Pmax, Qd > Qs: shortage Qd − Qs. Only Qs is sold; the last buyer would pay Pb, the black-market price. Red: deadweight loss.")

# long-run rent control: SR supply steep, LR supply flat
rc = Fig(aria="Rent control: shortage grows in the long run as supply becomes more elastic", xl="Rented homes", yl="Rent")
rc.line(*D, "d", "D", off=(4, 14)).line((4, 2), (6, 8), "s", "S SR", off=(4, 0)).line((0.5, 2.3), (9.5, 7.7), "o", "S LR", off=(-2, -8), anchor="end")
rc.path([(0, 3), (9.4, 3)], "b").text((9.4, 3), "Max rent", "t-b", off=(0, -6), anchor="end")
rc.guide((5, 5), None, "Re").pt((4.33, 3), hollow=True).pt((1.67, 3), hollow=True).pt((7, 3), hollow=True)
rc.text((4.33, 3), "SR", "t-sm", off=(0, 14), anchor="middle").text((1.67, 3), "LR", "t-sm", off=(0, 14), anchor="middle")
FIG_RC = fig(rc, caption="Short run: landlords can't quickly withdraw homes, so the shortage is small. Long run: supply is more elastic, homes are sold or converted, the shortage widens.")

# minimum price Pf = 7: Qd = 3, Qs = 7; government buys 4 units
mn = Fig(aria="Minimum price above equilibrium: surplus bought by the government")
mn.poly([(3, 0), (3, 7), (7, 7), (7, 0)], "fa")
mn.line(*D, "d", "D", off=(4, 14)).line(*S, "s", "S", off=(4, 2))
mn.path([(0, 7), (9.4, 7)], "b").text((9.4, 7), "Pf", "t-b", off=(0, -6), anchor="end")
mn.guide((5, 5), "Qe", "Pe").guide((3, 7), "Qd").guide((7, 7), "Qs").pt((5, 5)).pt((3, 7), hollow=True).pt((7, 7), hollow=True)
mn.text((5, 7), "surplus", "t-sm", off=(0, -6), anchor="middle")
FIG_MIN = fig(mn, caption="At Pf, Qs > Qd: surplus Qs − Qd. To hold the price the government buys the surplus: cost = Pf × (Qs − Qd), the amber area.")

# minimum wage
mw = Fig(aria="National minimum wage above equilibrium: unemployment", xl="Quantity of labour", yl="Wage", xsym="L", ysym="W")
mw.line(*D, "d", "DL", off=(4, 14)).line(*S, "s", "SL", off=(4, 2))
mw.path([(0, 6.5), (9.4, 6.5)], "b").text((9.4, 6.5), "NMW", "t-b", off=(0, -6), anchor="end")
mw.guide((5, 5), "Le", "We").guide((3.5, 6.5), "L1").guide((6.5, 6.5), "L2").pt((5, 5))
mw.text((5, 6.5), "unemployment", "t-sm", off=(0, -6), anchor="middle")
FIG_MW = fig(mw, caption="Employment falls Le → L1; labour supplied rises to L2. Unemployment = L2 − L1. Smaller if demand for labour is inelastic.")

# buffer stock, price band, harvest = vertical supply
bf = Fig(aria="Buffer stock price band: buy in good harvests, sell in bad harvests")
bf.line((0.5, 9.5), (9.5, 0.5), "d", "D", off=(4, 14))
for x, lab in ((2, "S bad"), (5, "S normal"), (8, "S good")):
    bf.line((x, 0), (x, 9.6), "s" if x == 5 else "o", lab, off=(0, -4), anchor="middle")
bf.path([(0, 6.5), (9.6, 6.5)], "b").text((0.2, 6.5), "Pmax", "t-b", off=(0, -5))
bf.path([(0, 3.5), (9.6, 3.5)], "gr").text((0.2, 3.5), "Pmin", "t-gr", off=(0, 15))
bf.pt((5, 5)).pt((8, 2), hollow=True).pt((2, 8), hollow=True)
bf.arrow((6.5, 3.5), (8, 3.5)).text((7.25, 3.5), "buy", "t-sm", off=(0, -6), anchor="middle")
bf.arrow((3.5, 6.5), (2, 6.5)).text((2.75, 6.5), "sell", "t-sm", off=(0, 15), anchor="middle")
FIG_BUF = fig(bf, caption="Good harvest: price would fall below Pmin, so the agency buys the gap and stores it. Bad harvest: price would rise above Pmax, so it sells from stock.")

# income stabilisation: inelastic D, unit-elastic Y (PQ = 25)
yi = Fig(aria="Buffer stock to stabilise farm incomes: unit-elastic curve Y")
yi.line((3, 9), (7.25, 0.5), "d", "D", off=(4, -2))
yi.curve(lambda q: 25 / q, 2.9, 9.5, "gr", "Y (P×Q constant)", off=(0, 18), anchor="end")
for x, lab in ((3.5, "Sbad"), (5, "S"), (7, "Sgood")):
    yi.line((x, 0), (x, 9.6), "o", lab, off=(0, -4), anchor="middle")
yi.pt((5, 5), "a").pt((7, 25 / 7), "b").pt((7, 1), hollow=True).pt((3.5, 25 / 3.5), "d", off=(-8, -6), anchor="end").pt((3.5, 8), hollow=True)
FIG_YI = fig(yi, caption="The agency sets price on Y, not D. Good harvest: price only falls to b (buys the excess). Bad harvest: price only rises to d (releases stock). Income P × Q stays at its target.")


def build():
    C = []
    C.append(card("cover", "Start", "Government microeconomic intervention", "Cover", """
<p class="sec" style="margin:0">CAIE 9708 · AS Level · Chapter 3</p>
<p class="cover-k">Ch3</p>
<h1>Government microeconomic intervention</h1>
<p class="lede">Built from Puan Zaihan's Chapter 3 handouts: indirect taxes, subsidies, maximum and minimum prices, direct provision and buffer stocks.</p>
<div class="stat"><div><b>6</b>policies</div><div><b>6</b>worked examples</div><div><b>40</b>flashcards</div><div><b>20</b>quiz questions</div></div>
<p class="swipehint">Swipe left to start. Tap ☰ for contents.</p>
<p><a href="index.html">Open Revision Hub</a></p>""", sec="Start"))

    C.append(card("big", "Start", "The big picture", "Overview", """
<h2>How Chapter 3 fits together</h2>
<p>Chapter 2 showed the free market reaching an equilibrium. Chapter 3 asks: <b>what if that equilibrium is wrong</b> for society, and what can the government do? Every policy here is drawn on the same demand and supply diagram, and every answer follows the same four steps.</p>
<div class="chain"><span>Why intervene? (failure)</span><i>→</i><span>What the policy does to D or S</span><i>→</i><span>New P and Q</span><i>→</i><span>Stakeholders &amp; welfare</span><i>→</i><span>Does it work? (PED, PES, cost, time)</span></div>
<div class="toc-mini">
<button type="button" data-goto="why"><b>3.1</b><span>Reasons to intervene</span></button>
<button type="button" data-goto="tx1"><b>3.2.1</b><span>Indirect taxes</span></button>
<button type="button" data-goto="sb1"><b>3.2.2</b><span>Subsidies</span></button>
<button type="button" data-goto="mx1"><b>3.2.3</b><span>Maximum price</span></button>
<button type="button" data-goto="mn1"><b>3.2.3</b><span>Minimum price</span></button>
<button type="button" data-goto="dp1"><b>3.2.5</b><span>Direct provision</span></button>
<button type="button" data-goto="bf1"><b>3.2.6</b><span>Buffer stocks</span></button>
<button type="button" data-goto="cmp"><b>AO3</b><span>Which policy?</span></button>
</div>
<div class="tw"><table><tr><th>Paper</th><th>How Chapter 3 is tested</th></tr>
<tr><td class="k">Paper 1</td><td>Read a tax/subsidy diagram: tax per unit, incidence, revenue, subsidy cost. Shortage or surplus from a price control. Which statement is <b>not</b> correct.</td></tr>
<tr><td class="k">Paper 2 B</td><td>(a) explain a policy with a diagram and "consider"; (b) "assess whether X is the best way to…". Recent: maximum price vs transfers for rice; buffer stocks.</td></tr></table></div>""", sec="Overview"))

    # ---------- 3.1 ----------
    C.append(card("why", "3.1 Why intervene", "Reasons for intervention", "Concept", """
<h2>Why governments intervene</h2>
<p>The government's first job is <b>enabling</b>: political stability and secure <b>property rights</b> so markets can work at all. It steps in directly when a market fails or gives an outcome society rejects.</p>
<div class="two">
<div><h4>1 · Public goods</h4><p>Non-excludable, so consumers <b>free-ride</b>. No firm can profit → <b>zero provision</b> (street lighting, defence). <b>Fix:</b> direct provision from taxes.</p></div>
<div><h4>2 · Merit goods</h4><p><b>Information failure</b>: consumers undervalue the benefit → under-consumed, under-produced (education, vaccines). <b>Fix:</b> subsidy, direct provision.</p></div>
<div><h4>3 · Demerit goods</h4><p>Consumers underestimate the harm → over-consumed (cigarettes, sugary drinks). <b>Fix:</b> indirect tax, minimum price.</p></div>
<div><h4>4 · Unacceptable prices</h4><p>Rents too high (homelessness) or farm prices too low (poor farmers). <b>Fix:</b> maximum or minimum price, buffer stock.</p></div>
</div>
<div class="def"><span class="lab">Key idea · Misallocation</span><p>Too few resources go to merit goods and too many to demerit goods, so society is worse off than it could be. Intervention aims to move output towards the <b>socially optimal</b> level.</p></div>
<div class="note tip"><b>Use it in essays</b>Open every Chapter 3 essay by naming the failure the policy targets. "A tax on sugary drinks aims to correct over-consumption of a demerit good caused by information failure."</div>""", sec="3.1 · Reasons"))

    # ---------- 3.2.1 indirect taxes ----------
    C.append(card("tx1", "3.2.1 Indirect taxes", "Specific vs ad valorem", "Concept", """
<h2>Indirect taxes</h2>
<div class="def"><span class="lab">Definition · Indirect tax</span><p>A tax on spending on goods and services, paid to the government by the <b>seller</b>, who can pass part of it on to consumers through a higher price.</p></div>
<div class="two">
<div><h4>Specific (unit) tax</h4><p>A <b>fixed amount per unit</b> (e.g. 50 sen per litre). Supply shifts up <b>in parallel</b> by the tax.</p></div>
<div><h4 class="t">Ad valorem tax</h4><p>A <b>percentage of price</b> (e.g. 10% sales tax). Supply <b>pivots</b>: the gap widens as price rises. 10% of $100 = $10; of $200 = $20.</p></div>
</div>
<p><b>Two kinds:</b> <b>excise taxes</b> on particular goods (petrol, cigarettes, alcohol) and <b>general taxes</b> on most spending (sales tax, VAT/GST; Malaysia's SST).</p>
<h3>Why governments use them</h3>
<ul>
<li><b>Revenue</b> to fund spending, best on goods with inelastic demand.</li>
<li><b>Reduce consumption</b> of demerit goods (tobacco, sugar-sweetened drinks).</li>
<li><b>Switch spending away from imports</b> to domestic goods.</li>
<li><b>Redistribute income</b> by taxing luxuries at higher rates.</li>
</ul>""", sec="3.2.1 · Indirect taxes"))

    C.append(card("tx2", "3.2.1 Indirect taxes", "Market outcomes of a tax", "Concept", """
<h2>What a specific tax does to the market</h2>
@FIG_TAX@
<div class="tw wide"><table><tr><th>Outcome</th><th>Before</th><th>After</th></tr>
<tr><td class="k">Quantity</td><td>Q*</td><td>Falls to Qt</td></tr>
<tr><td class="k">Price paid by consumers</td><td>P*</td><td>Rises to Pc, by <b>less than the tax</b></td></tr>
<tr><td class="k">Price kept by producers</td><td>P*</td><td>Falls to Pp = Pc − tax</td></tr>
<tr><td class="k">Tax revenue</td><td>0</td><td>(Pc − Pp) × Qt</td></tr></table></div>
<div class="note trap"><b>Label this</b>D, S, S + tax with a shift arrow; Pc, P*, Pp and Q*, Qt dashed to the axes; shade and name revenue and DWL. The vertical gap between S and S + tax <b>is the tax per unit</b>.</div>""", sec="3.2.1 · Diagram"))

    C.append(card("tx3", "3.2.1 Indirect taxes", "Tax incidence & elasticity", "Concept", """
<h2>Who really pays? Tax incidence</h2>
<div class="def"><span class="lab">Definition · Tax incidence</span><p>The distribution of the tax burden between consumers and producers. Consumers' burden = \\(P_c - P^*\\) per unit; producers' burden = \\(P^* - P_p\\) per unit.</p></div>
@FIG_INC@
<p><b>Rule:</b> the burden falls more heavily on the side that is <b>less price-responsive</b>. Inelastic demand (PED low) → consumers pay most. Inelastic supply (PES low) → producers pay most.</p>
<div class="tw"><table><tr><th>Case</th><th>Who pays all of it</th></tr>
<tr><td class="k">Perfectly inelastic D</td><td>Consumers (price rises by full tax)</td></tr>
<tr><td class="k">Perfectly elastic D</td><td>Producers (price unchanged)</td></tr>
<tr><td class="k">Perfectly inelastic S</td><td>Producers</td></tr>
<tr><td class="k">Perfectly elastic S</td><td>Consumers</td></tr></table></div>
<div class="note tip"><b>Shortcut</b>Consumers' share \\(= \\dfrac{PES}{PES + |PED|}\\). Check it in Worked example 1.</div>""", sec="3.2.1 · Incidence"))

    C.append(card("tx4", "3.2.1 Indirect taxes", "Stakeholders & welfare", "Concept", """
<h2>Consequences of an indirect tax</h2>
<div class="two">
<div><h4 class="r">Consumers</h4><p>Pay a higher price Pc and buy less (Qt). Lose consumer surplus.</p></div>
<div><h4 class="r">Producers</h4><p>Keep a lower price Pp and sell less, so revenue falls from P* × Q* to Pp × Qt. Lose producer surplus.</p></div>
<div><h4 class="g">Government</h4><p>Gains revenue (Pc − Pp) × Qt to spend elsewhere. Budget improves.</p></div>
<div><h4 class="r">Workers</h4><p>Lower output → fewer workers needed → some unemployment.</p></div>
</div>
<h3>Welfare</h3>
<p>Part of the lost CS and PS becomes government revenue (a transfer). The rest, the <b>triangle</b> between Qt and Q*, is gained by nobody: <b>deadweight (welfare) loss</b>.</p>
<div class="note link"><b>But…</b>For a <b>demerit good</b> the free-market Q* is already too high, so cutting output can <b>raise</b> society's welfare. The DWL argument applies to an efficient market, not one with information failure. Strong AO3 point.</div>""", sec="3.2.1 · Stakeholders"))

    C.append(card("tx5", "3.2.1 Indirect taxes", "Advantages & disadvantages", "Concept", """
<h2>Indirect taxes: for and against</h2>
<div class="two">
<div><h4 class="g">Advantages</h4><ul>
<li><b>Broad tax base</b>: everyone who spends pays, including tourists.</li>
<li><b>Flexible</b>: rates change quickly in a budget.</li>
<li><b>No disincentive to work</b>, unlike income tax.</li>
<li><b>Targeted</b> at specific aims (tobacco, sugar, carbon).</li>
<li><b>Freedom of choice</b>: pay only if you buy.</li></ul></div>
<div><h4 class="r">Disadvantages</h4><ul>
<li><b>Regressive / inequitable</b>: takes a larger share of poor households' income.</li>
<li><b>Revenue depends on PED</b>; and if PED is low, consumption barely falls.</li>
<li><b>Deadweight loss</b> in otherwise efficient markets.</li>
<li><b>Inflationary</b>: raises the price level.</li>
<li>Encourages <b>smuggling</b> and illegal markets (cigarettes).</li></ul></div>
</div>
<div class="note tip"><b>The PED trade-off</b>Inelastic demand gives high revenue but little fall in consumption. Elastic demand cuts consumption but raises little revenue. A tax can't maximise both aims.</div>""", sec="3.2.1 · Evaluation"))

    # ---------- 3.2.2 subsidies ----------
    C.append(card("sb1", "3.2.2 Subsidies", "What a subsidy is, and why", "Concept", """
<h2>Subsidies</h2>
<div class="def"><span class="lab">Definition · Subsidy</span><p>A payment by the government to producers, usually a <b>fixed amount per unit</b> of output (a specific subsidy), which lowers their costs of production.</p></div>
<p>More broadly, any government assistance: cash, low- or zero-interest loans, below-market provision, tax relief.</p>
<h3>Five reasons</h3>
<ul>
<li><b>Raise producers' revenue and incomes</b>, most often farmers.</li>
<li><b>Make necessities affordable</b> to low-income consumers (lower price paid).</li>
<li><b>Encourage merit goods</b>: education, vaccinations, public transport.</li>
<li><b>Support growing industries</b>: solar power, biofuels, EVs.</li>
<li><b>Encourage exports</b>: a lower price makes them competitive abroad.</li>
</ul>
<div class="note link"><b>Malaysia</b>Fuel (RON95, diesel), cooking oil and rice have all been subsidised; since 2024 the government has moved towards <b>targeted</b> subsidies to cut the budget cost.</div>""", sec="3.2.2 · Subsidies"))

    C.append(card("sb2", "3.2.2 Subsidies", "Market outcomes of a subsidy", "Concept", """
<h2>What a specific subsidy does</h2>
@FIG_SUB@
<p>The subsidy lowers the cost of every unit by s, so supply shifts <b>down (right) in parallel</b> to S2 = S1 − s. Demand doesn't move.</p>
<div class="tw wide"><table><tr><th>Outcome</th><th>Change</th></tr>
<tr><td class="k">Quantity</td><td>Rises Q* → Qsb</td></tr>
<tr><td class="k">Price paid by consumers</td><td>Falls P* → Pc, by <b>less than the subsidy</b></td></tr>
<tr><td class="k">Price received by producers</td><td>Rises P* → Pp = Pc + s</td></tr>
<tr><td class="k">Government cost</td><td>(Pp − Pc) × Qsb = s × Qsb</td></tr></table></div>
<div class="note trap"><b>Common error</b>Consumers pay Pc, producers receive Pp. The gap Pp − Pc <b>is</b> the subsidy per unit. Don't label Pp on the new supply curve S2; it's on S1 above Qsb.</div>""", sec="3.2.2 · Diagram"))

    C.append(card("sb3", "3.2.2 Subsidies", "Stakeholders, welfare & incidence", "Concept", """
<h2>Who gains and who pays</h2>
<div class="two">
<div><h4 class="g">Consumers</h4><p>Lower price, more bought. CS rises.</p></div>
<div><h4 class="g">Producers</h4><p>Higher price received, more sold. Revenue rises from P* × Q* to Pp × Qsb. PS rises.</p></div>
<div><h4 class="g">Workers</h4><p>More output → more jobs.</p></div>
<div><h4 class="r">Government &amp; taxpayers</h4><p>Pays s × Qsb. Must cut spending elsewhere, raise taxes or borrow (budget deficit): an <b>opportunity cost</b>.</p></div>
<div><h4 class="r">Foreign producers</h4><p>Export subsidies undercut them in world markets.</p></div>
</div>
<h3>Welfare</h3>
<p>Government spending = gain in CS + gain in PS + <b>triangle a</b>. The triangle is a <b>deadweight loss</b> from producing beyond Q* (over-allocation of resources), <i>unless</i> the good is a merit good that was under-consumed.</p>
<h3>Incidence of a subsidy</h3>
<p>Consumers' share per unit = \\(P^* - P_c\\); producers' share = \\(P_p - P^*\\). The <b>more inelastic</b> side gets the larger share: inelastic demand → consumers benefit most; inelastic supply → producers benefit most.</p>""", sec="3.2.2 · Stakeholders"))

    C.append(card("sb4", "3.2.2 Subsidies", "Advantages & disadvantages", "Concept", """
<h2>Subsidies: for and against</h2>
<div class="two">
<div><h4 class="g">Advantages</h4><ul>
<li>Corrects <b>under-consumption of merit goods</b>.</li>
<li>Lowers prices of necessities: helps the poor, cuts cost of living.</li>
<li>Supports farm incomes and jobs.</li>
<li>Helps new or strategic industries grow (infant industries, green tech).</li>
<li>Can be targeted at particular groups.</li></ul></div>
<div><h4 class="r">Disadvantages</h4><ul>
<li><b>Opportunity cost</b>: money not spent on schools or hospitals; higher taxes or debt.</li>
<li>Over-production and <b>DWL</b> in efficient markets.</li>
<li>Firms may become <b>inefficient</b> and dependent; hard to remove politically.</li>
<li>Blanket subsidies <b>leak</b> to the rich and to foreigners (e.g. fuel smuggling across borders).</li>
<li>Effect depends on elasticity: if supply is inelastic, producers keep most of it.</li></ul></div>
</div>""", sec="3.2.2 · Evaluation"))

    # ---------- 3.2.3 maximum price ----------
    C.append(card("mx1", "3.2.3 Maximum price", "Maximum price: shortage", "Concept", """
<h2>Maximum price (price ceiling)</h2>
<div class="def"><span class="lab">Definition · Maximum price</span><p>A legal upper limit on price, set <b>below</b> the equilibrium price; sellers may not charge more. Aim: make necessities <b>affordable</b> for low-income consumers.</p></div>
<p>It only has an effect if set <b>below</b> Pe. Set above Pe, the market simply clears at Pe and the ceiling does nothing.</p>
@FIG_MAX@
<p>At Pmax quantity supplied contracts to Qs, quantity demanded extends to Qd: <b>excess demand (shortage) = Qd − Qs</b>. The market can't clear because price can't rise.</p>""", sec="3.2.3 · Max price"))

    C.append(card("mx2", "3.2.3 Maximum price", "Consequences of a maximum price", "Concept", """
<h2>Five consequences</h2>
<ol>
<li><b>Shortage</b> of Qd − Qs.</li>
<li><b>Non-price rationing</b>: the price mechanism can't ration, so the good goes by queues (first-come-first-served), coupons, or <b>favouritism</b>. Those in greatest need may miss out: inequitable.</li>
<li><b>Black (parallel) markets</b>: illegal resale above Pmax. Buyers will pay up to Pb for the last unit; this defeats the policy's aim.</li>
<li><b>Welfare loss</b>: only Qs is traded. Some PS transfers to consumers, but the triangle between Qs and Qe is lost: <b>under-allocation</b> of resources.</li>
<li><b>Long run:</b> supply becomes more elastic, so the <b>shortage grows</b>, and quality falls as producers cut maintenance.</li>
</ol>
@FIG_RC@""", sec="3.2.3 · Consequences"))

    C.append(card("mx3", "3.2.3 Maximum price", "Stakeholders & fixing the shortage", "Concept", """
<h2>Stakeholders</h2>
<div class="two">
<div><h4>Consumers</h4><p><b>Mixed.</b> Those who buy pay less and gain PS transferred from producers; those who can't buy lose out.</p></div>
<div><h4 class="r">Producers</h4><p>Lose: revenue falls from Pe × Qe to Pmax × Qs; lose PS to consumers and to DWL.</p></div>
<div><h4 class="r">Workers</h4><p>Output falls Qe → Qs → job losses.</p></div>
<div><h4>Government</h4><p>No direct budget cost (only enforcement), and may gain <b>popularity</b> with consumers.</p></div>
</div>
<h3>How to reduce the shortage</h3>
<ul>
<li><b>Shift S right</b> to meet D at Pmax: subsidise producers, produce the good itself, or <b>release stocks</b> (not possible for perishables like bread).</li>
<li><b>Shift D left</b>: encourage cheaper substitutes. But this limits consumption, which defeats the aim.</li>
</ul>
<h3>Advantages vs disadvantages</h3>
<p><b>For:</b> affordability, less poverty, protects consumers from exploitation. <b>Against:</b> shortage, queues, black market, lower profits and investment, rich and poor gain equally, enforcement cost.</p>""", sec="3.2.3 · Stakeholders"))

    C.append(card("mx4", "3.2.3 Maximum price", "Rent and food controls", "Application", """
<h2>Real examples</h2>
<div class="two">
<div><h4>Rent controls</h4><p>A legal maximum rent below the market level, to help low-income tenants. Long run: fewer homes to let, poorer maintenance, long waiting lists. The UK largely abolished them in the late 1980s and instead expanded supply (housing associations, buy-to-let).</p></div>
<div><h4>Food price controls</h4><p>Used when food prices spike (2008–09). Same pattern: lower prices, shortages, queues, black markets, lower farm incomes and jobs, but political popularity.</p></div>
</div>
<div class="note link"><b>Malaysia</b>Ceilings on chicken and eggs in 2022 led to shortages, so the government paired them with <b>subsidies to producers</b> (shifting S right) before floating chicken prices in late 2023. Festive-season maximum price schemes cap selected goods under the Price Control and Anti-Profiteering Act 2011.</div>
<div class="note tip"><b>AO3 for any maximum-price essay</b>Effectiveness depends on: how far below Pe it's set; PES (long run worse); whether it's combined with a subsidy or stock release; enforcement against black markets; and whether targeted cash transfers would help the poor more cheaply.</div>""", sec="3.2.3 · Applications"))

    # ---------- minimum price ----------
    C.append(card("mn1", "3.2.3 Minimum price", "Minimum price: surplus", "Concept", """
<h2>Minimum price (price floor)</h2>
<div class="def"><span class="lab">Definition · Minimum price</span><p>A legal lower limit on price, set <b>above</b> the equilibrium price; sellers may not charge less.</p></div>
<p>Two main uses: <b>price support for farmers</b> (product market) and the <b>minimum wage</b> (labour market). Also used to cut consumption of demerit goods (minimum unit pricing of alcohol).</p>
<p>Only effective if set <b>above</b> Pe.</p>
@FIG_MIN@
<p>Why farmers? Farm prices are <b>unstable</b> (low PED and low PES, weather shocks) and farm incomes <b>low</b> (low YED for food). A floor raises the price; the government buys the surplus, shifting demand to "D + government purchases".</p>""", sec="3.2.3 · Min price"))

    C.append(card("mn2", "3.2.3 Minimum price", "Consequences & stakeholders", "Concept", """
<h2>Consequences of agricultural price floors</h2>
<ul>
<li><b>Surplus</b> Qs − Qd that the government must buy, then <b>dispose of</b>: store it (storage costs), export it with a subsidy (more cost), or send it as aid (hurts farmers in developing countries).</li>
<li><b>Firm inefficiency</b>: high-cost farms are protected from cheaper competitors.</li>
<li><b>Welfare loss</b>: consumers lose CS; producers gain. Once government spending (taxpayers' opportunity cost) is counted, society loses: <b>over-allocation</b> of resources.</li>
</ul>
<div class="two">
<div><h4 class="r">Consumers</h4><p>Pay more (Pf &gt; Pe), buy less. Good only if it's a demerit good.</p></div>
<div><h4 class="g">Producers</h4><p>Higher price; if the government buys the surplus, revenue rises from Pe × Qe to Pf × Qs.</p></div>
<div><h4 class="g">Workers</h4><p>More output → more farm jobs.</p></div>
<div><h4 class="r">Government</h4><p>Buying, storing and exporting the surplus is a budget burden paid by taxpayers.</p></div>
<div><h4 class="r">Other countries</h4><p>Dumped surpluses lower world prices and hurt unsupported farmers in poorer countries.</p></div>
</div>""", sec="3.2.3 · Consequences"))

    C.append(card("mn3", "3.2.3 Minimum price", "Quotas, the CAP & minimum wage", "Application", """
<h2>Other ways to hold the floor</h2>
<ul><li><b>Production quotas</b>: limit supply so it doesn't exceed Qd at Pmin. Price is held without buying a surplus, but only quota-holders benefit.</li>
<li><b>Raise demand</b>: advertising, or restricting imports (tariffs) so demand shifts to domestic output.</li></ul>
<div class="note link"><b>EU Common Agricultural Policy</b>Guaranteed prices produced "butter mountains and wine lakes"; at its peak the CAP took up to 70% of the EU budget, and tariffs were needed to keep cheap imports out.</div>
<h3>Minimum wage</h3>
@FIG_MW@
<p>A national minimum wage aims to end <b>poverty pay</b>. Above We, firms hire fewer (L1) while more want to work (L2): <b>unemployment L2 − L1</b>. Labour-intensive firms (cleaning, hairdressing) are hit hardest.</p>
<div class="note tip"><b>Evaluate</b>Malaysia's minimum wage is RM1,700 a month (from 2025). Job losses are small if labour demand is inelastic, if higher pay raises productivity, or if spending by better-paid workers raises demand for labour.</div>""", sec="3.2.3 · Applications"))

    # ---------- 3.2.5 direct provision ----------
    C.append(card("dp1", "3.2.5 Direct provision", "Direct provision", "Concept", """
<h2>Direct provision of goods and services</h2>
<div class="def"><span class="lab">Definition · Direct provision</span><p>The government itself produces and supplies a good or service, usually free or below cost at the point of use, financed through taxation.</p></div>
<p><b>Aims:</b> fix the <b>free-rider problem</b> (zero provision of public goods: defence, street lighting) and <b>under-consumption of merit goods</b> caused by positive externalities and imperfect information (education, healthcare).</p>
<div class="two">
<div><h4>Direct provision</h4><p>Government produces it: government schools, government hospitals, the police.</p></div>
<div><h4 class="t">Indirect provision</h4><p>Government <b>pays for</b> it but a private firm supplies it: subsidised private clinics, contracted bus operators.</p></div>
</div>
<p><b>Key areas:</b> healthcare and education (treated as rights), utilities (water, electricity, public transport), defence and public safety.</p>
<div class="note link"><b>Contrast across countries</b>UK: free NHS for 70+ years. USA: free care limited to those who can't pay; others insure. Cuba: charges for most care. Sub-Saharan Africa: only basic free care. Malaysia: government clinics and hospitals charge token fees.</div>""", sec="3.2.5 · Direct provision"))

    C.append(card("dp2", "3.2.5 Direct provision", "Benefits & challenges", "Concept", """
<h2>Direct provision: for and against</h2>
<div class="two">
<div><h4 class="g">Benefits</h4><ul>
<li><b>Equitable access</b> regardless of income.</li>
<li><b>Quality control</b>: standards enforced in health and education.</li>
<li><b>Market stability</b>: consistent utilities; no private monopoly.</li>
<li><b>Social welfare</b>: less inequality, better health, social cohesion.</li>
<li>Only way to provide <b>pure public goods</b>.</li></ul></div>
<div><h4 class="r">Challenges</h4><ul>
<li><b>Inefficiency</b>: no profit motive or competition → waste, little innovation.</li>
<li><b>Cost</b>: funded from taxes → opportunity cost.</li>
<li><b>Political interference</b> with quality and priorities.</li>
<li>Free at point of use → <b>excess demand</b>, waiting lists (zero price).</li>
<li>Government may misjudge how much to provide (information failure).</li></ul></div>
</div>
<div class="note tip"><b>Diagram idea</b>For a merit good, direct provision at zero price: quantity consumed rises to where D meets the horizontal axis. If capacity is fixed below that, you get queues: show it with a vertical supply line.</div>""", sec="3.2.5 · Evaluation"))

    # ---------- 3.2.6 buffer stocks ----------
    C.append(card("bf1", "3.2.6 Buffer stocks", "Buffer stocks: price band", "Concept", """
<h2>Buffer stock schemes</h2>
<div class="def"><span class="lab">Definition · Buffer stock scheme</span><p>A scheme that stabilises the price of a commodity by <b>buying and storing</b> it when supply is plentiful and <b>selling from stock</b> when supply is scarce.</p></div>
<p>Why needed: farm supply is <b>unpredictable</b> (weather, pests, disease) and demand is <b>price inelastic</b>, so small supply changes cause big price swings.</p>
@FIG_BUF@
<ul>
<li>The agency sets a <b>minimum and maximum price</b> (a target band). Inside the band, it does nothing.</li>
<li><b>Good harvest:</b> price would fall below Pmin → it <b>buys</b> the excess at Pmin, demand shifts right, price returns to the band.</li>
<li><b>Bad harvest:</b> price would rise above Pmax → it <b>sells</b> from stock, supply shifts right, price is held at Pmax.</li>
</ul>""", sec="3.2.6 · Buffer stocks"))

    C.append(card("bf2", "3.2.6 Buffer stocks", "Buffer stocks: stable incomes", "Concept", """
<h2>Stabilising farm incomes instead</h2>
<p>Holding <b>price</b> constant doesn't hold <b>income</b> constant, because quantity changes. To fix income \\(P \\times Q\\), the agency sets price along a curve <b>Y</b> with <b>unit elasticity</b> (PED = −1), on which total revenue is the same at every point.</p>
@FIG_YI@
<ul>
<li><b>Good harvest</b> (Q rises): price may fall only to the point on Y, not to the free-market price on D. The agency buys the gap between output and what consumers want at that price.</li>
<li><b>Bad harvest</b> (Q falls): price may rise only to the point on Y. The agency releases stock so consumers can buy more at that price.</li>
</ul>
<div class="note trap"><b>Don't mix them up</b>Price band: intervene only outside the band. Income scheme: intervene <b>every</b> time output changes, using the unit-elastic curve.</div>""", sec="3.2.6 · Income scheme"))

    C.append(card("bf3", "3.2.6 Buffer stocks", "Advantages & disadvantages", "Concept", """
<h2>Buffer stocks: for and against</h2>
<div class="two">
<div><h4 class="g">Advantages</h4><ul>
<li><b>Stable prices</b> for consumers and stable <b>incomes</b> for farmers.</li>
<li>Less uncertainty → farmers can <b>plan and invest</b>.</li>
<li><b>Food security</b>: stock to release in a bad harvest.</li>
<li>Keeps farmers in the industry, protecting rural jobs.</li>
<li>Can be self-financing: buy low, sell high.</li></ul></div>
<div><h4 class="r">Disadvantages</h4><ul>
<li><b>Costs</b> of buying, storing and administering.</li>
<li>Only for <b>storable</b> goods, not perishables.</li>
<li>If Pmin is set <b>too high</b>, stock piles up, funds run out and the scheme collapses (International Tin Agreement, 1985).</li>
<li>A run of bad harvests empties the stock.</li>
<li>Protects inefficient producers; open to corruption.</li></ul></div>
</div>
<div class="note link"><b>Malaysia</b>The government keeps a national rice stockpile (managed by BERNAS) to release when supply is short: a buffer stock used for food security.</div>""", sec="3.2.6 · Evaluation"))

    C.append(card("cmp", "Compare", "Which policy?", "Compare", """
<h2>All six policies side by side</h2>
<div class="tw wide"><table><tr><th>Policy</th><th>Curve</th><th>P</th><th>Q</th><th>Budget</th><th>Main weakness</th></tr>
<tr><td class="k">Indirect tax</td><td>S up/left</td><td>↑ (less than tax)</td><td>↓</td><td>+ revenue</td><td>Regressive; weak if PED low</td></tr>
<tr><td class="k">Subsidy</td><td>S down/right</td><td>↓ (less than subsidy)</td><td>↑</td><td>− cost</td><td>Opportunity cost; leaks</td></tr>
<tr><td class="k">Maximum price</td><td>None (line below Pe)</td><td>↓</td><td>↓ to Qs</td><td>≈ 0</td><td>Shortage, black market</td></tr>
<tr><td class="k">Minimum price</td><td>None (line above Pe)</td><td>↑</td><td>Sold ↓ to Qd</td><td>− if buys surplus</td><td>Surplus, disposal</td></tr>
<tr><td class="k">Direct provision</td><td>Govt supplies</td><td>0 or low</td><td>↑</td><td>− large</td><td>Inefficiency, cost</td></tr>
<tr><td class="k">Buffer stock</td><td>Shifts D or S as needed</td><td>Stable</td><td>Stable to market</td><td>− (can recover)</td><td>Storage; floor too high</td></tr></table></div>
<h3>"Is X the best way to…?" judgement frame</h3>
<p>Best compared with what? Name a rival policy, then judge on <b>effectiveness</b> (depends on PED/PES), <b>cost</b> (budget, opportunity cost), <b>equity</b> (who gains), <b>side-effects</b> (shortage, black market, DWL) and <b>time</b> (short run vs long run).</p>""", sec="Evaluation · Compare"))

    # ---------- worked examples ----------
    C.append(card("we1", "Worked examples", "Tax: incidence, revenue, DWL", "Worked example", r"""
<h2>Specific tax from equations</h2>
<p><b>Q:</b> \(Q_d = 100 - 10P\), \(Q_s = -20 + 20P\). A specific tax of $1.50 per unit is imposed. Find the new prices, the incidence, the tax revenue and the deadweight loss.</p>
<ol class="steps">
<li>Before: \(100 - 10P = -20 + 20P \Rightarrow 30P = 120 \Rightarrow P^* = \$4,\ Q^* = 60\).</li>
<li>Producers keep \(P - 1.5\): \(Q_s = -20 + 20(P - 1.5) = -50 + 20P\).</li>
<li>\(100 - 10P = -50 + 20P \Rightarrow 30P = 150 \Rightarrow \boxed{P_c = \$5},\ Q_t = 50\); \(\boxed{P_p = 5 - 1.5 = \$3.50}\).</li>
<li>Incidence: consumers \(5 - 4 = \$1\) (two thirds); producers \(4 - 3.5 = \$0.50\) (one third).</li>
<li>Revenue \(= 1.5 \times 50 = \boxed{\$75}\). DWL \(= \tfrac12 \times 1.5 \times (60 - 50) = \boxed{\$7.50}\).</li>
<li>Check with elasticities at \(P^* = 4\): \(|PED| = 10 \times \tfrac{4}{60} = \tfrac23\), \(PES = 20 \times \tfrac{4}{60} = \tfrac43\). Consumers' share \(= \dfrac{4/3}{4/3 + 2/3} = \tfrac23\) ✓. Demand is less elastic, so consumers pay more.</li>
</ol>""", sec="Worked example 1 · Tax"))

    C.append(card("we2", "Worked examples", "Subsidy: cost and DWL", "Worked example", r"""
<h2>Specific subsidy from equations</h2>
<p><b>Q:</b> Same market, \(Q_d = 100 - 10P\), \(Q_s = -20 + 20P\). The government pays producers $1.50 per unit. Find Pc, Pp, the cost to the government and the welfare loss.</p>
<ol class="steps">
<li>Producers receive \(P + 1.5\): \(Q_s = -20 + 20(P + 1.5) = 10 + 20P\).</li>
<li>\(100 - 10P = 10 + 20P \Rightarrow 30P = 90 \Rightarrow \boxed{P_c = \$3},\ Q_{sb} = 70\); \(\boxed{P_p = \$4.50}\).</li>
<li>Cost \(= 1.5 \times 70 = \boxed{\$105}\).</li>
<li>\(\Delta CS = (4 - 3) \times \tfrac{60 + 70}{2} = \$65\); \(\Delta PS = (4.5 - 4) \times \tfrac{60 + 70}{2} = \$32.50\).</li>
<li>DWL \(= 105 - (65 + 32.5) = \boxed{\$7.50} = \tfrac12 \times 1.5 \times (70 - 60)\) ✓. Spending exceeds the gains by the triangle.</li>
</ol>""", sec="Worked example 2 · Subsidy"))

    C.append(card("we3", "Worked examples", "Maximum price: shortage & welfare", "Worked example", r"""
<h2>Maximum price from equations</h2>
<p><b>Q:</b> Same market (\(P^* = \$4,\ Q^* = 60\)). A maximum price of $3 is set. Find the shortage, the black-market price, and the change in CS, PS and total welfare.</p>
<ol class="steps">
<li>\(Q_d = 100 - 30 = 70\), \(Q_s = -20 + 60 = 40\). Shortage \(= \boxed{30 \text{ units}}\).</li>
<li>Black-market price: what buyers pay for 40 units: \(40 = 100 - 10P \Rightarrow \boxed{P_b = \$6}\).</li>
<li>Before: D hits the price axis at $10, S at $1. \(CS = \tfrac12(60)(10 - 4) = \$180\); \(PS = \tfrac12(60)(4 - 1) = \$90\). Total \$270.</li>
<li>After: \(CS = \tfrac{(10 - 3) + (6 - 3)}{2} \times 40 = \$200\); \(PS = \tfrac12(40)(3 - 1) = \$40\). Total \$240.</li>
<li>Consumers (who get the good) gain \$20, producers lose \$50, DWL \(= \boxed{\$30} = \tfrac12(60 - 40)(6 - 3)\) ✓. Producers' revenue falls from \$240 to \$120.</li>
</ol>""", sec="Worked example 3 · Max price"))

    C.append(card("we4", "Worked examples", "Minimum price: cost of the surplus", "Worked example", r"""
<h2>Minimum price for farmers</h2>
<p><b>Q:</b> Same market (\(P^* = \$4,\ Q^* = 60\)). A minimum price of $5 is set and the government buys any surplus. Find the surplus, the cost to the government and farmers' revenue.</p>
<ol class="steps">
<li>\(Q_d = 100 - 50 = 50\), \(Q_s = -20 + 100 = 80\). Surplus \(= \boxed{30 \text{ units}}\).</li>
<li>Government cost \(= 5 \times 30 = \boxed{\$150}\), plus storage or export subsidy.</li>
<li>Farmers' revenue: before \(4 \times 60 = \$240\); after \(5 \times 80 = \boxed{\$400}\). Consumers spend \(5 \times 50 = \$250\), the government the other \$150.</li>
<li>Without government buying, farmers could only sell 50: revenue \(5 \times 50 = \$250\) and 30 units unsold.</li>
</ol>""", sec="Worked example 4 · Min price"))

    C.append(card("we5", "Worked examples", "Buffer stock for stable income", "Worked example", r"""
<h2>Income-stabilising buffer stock</h2>
<p><b>Q:</b> Demand for rubber is \(Q_d = 140 - 10P\) (Q in million kg). In a normal year 100m kg sell at $4, so farm income is $400m. The agency keeps income at $400m. What does it do after a good harvest of 125m kg, and after a bad harvest of 80m kg?</p>
<ol class="steps">
<li>Good harvest, no scheme: \(125 = 140 - 10P \Rightarrow P = \$1.50\); income \(= 1.5 \times 125 = \$187.5\text{m}\). Income collapses.</li>
<li>Target price \(= \dfrac{400}{125} = \boxed{\$3.20}\). Consumers buy \(140 - 32 = 108\); agency <b>buys</b> \(125 - 108 = \boxed{17\text{m kg}}\) costing \(17 \times 3.2 = \$54.4\text{m}\).</li>
<li>Bad harvest, no scheme: \(80 = 140 - 10P \Rightarrow P = \$6\); income \$480m.</li>
<li>Target price \(= \dfrac{400}{80} = \boxed{\$5}\). Consumers want \(140 - 50 = 90\); agency <b>releases</b> \(90 - 80 = \boxed{10\text{m kg}}\).</li>
<li>Over the two years it buys 17 and sells 10, so stock grows by 7m kg: watch for stockpiling if good years dominate.</li>
</ol>""", sec="Worked example 5 · Buffer stock"))

    C.append(card("we6", "Worked examples", "12-mark plan: max price vs transfers", "Worked example", """
<h2>Assess [12]</h2>
<p><b>Q (cf. 9708/22 M/J 2023 Q2b):</b> Assess whether a maximum price is the best way to help poor households afford a staple food such as rice.</p>
<ol class="steps">
<li><b>Intro:</b> define maximum price (legal ceiling below Pe); aim = affordability. Say you'll compare it with a subsidy and cash transfers.</li>
<li><b>For:</b> those who buy pay less (diagram: Pmax below Pe); quick, no budget cost; politically popular; protects from profiteering in a crisis.</li>
<li><b>Against:</b> shortage Qd − Qs; queues and favouritism mean the poor may not get it; black market at Pb; DWL; rich gain as much as poor; long run supply falls further as PES rises.</li>
<li><b>Alternatives:</b> subsidy lowers price <i>and</i> raises Q (no shortage) but costs s × Q; targeted cash transfers help only the poor and keep the price signal, but need data on who is poor.</li>
<li><b>Judgement:</b> a ceiling works only short term and close to Pe, ideally paired with stock release (BERNAS) or a producer subsidy. For lasting help, targeted transfers are better because they avoid shortages and cost less than a blanket subsidy.</li>
</ol>""", sec="Worked example 6 · Paper 2"))

    # ---------- exam technique ----------
    C.append(card("mist", "Exam technique", "Common mistakes", "Mistakes", """
<h2>Mistakes that cost marks</h2>
<ul>
<li>Saying consumers pay <b>the whole tax</b>. Price rises by <b>less than</b> the tax unless demand is perfectly inelastic.</li>
<li>Shifting <b>demand</b> for a tax or subsidy. Both shift <b>supply</b>.</li>
<li>Drawing a maximum price <b>above</b> Pe (no effect) or a minimum price <b>below</b> Pe.</li>
<li>Calling the gap a "surplus" under a maximum price. Ceiling → <b>shortage</b>; floor → <b>surplus</b>.</li>
<li>Saying a price control <b>shifts</b> a curve. It's a horizontal line; quantities move <b>along</b> D and S.</li>
<li>Forgetting the government's <b>opportunity cost</b> for subsidies, price support and direct provision.</li>
<li>Claiming DWL for a demerit-good tax without noting that free-market output was already too high.</li>
<li>Evaluating with "it depends" without saying <b>on what</b>: PED, PES, size of the tax or subsidy, time period, enforcement.</li>
</ul>
<h3>Diagram checklist</h3>
<ul><li>Price and Quantity axes, origin O.</li><li>For tax/subsidy: Pc, P*, Pp and Q*, Q1 all dashed to axes.</li><li>For controls: label Pmax/Pf, Qd and Qs, and name the shortage or surplus.</li><li>Shade and name: tax revenue, subsidy cost, DWL, government purchases.</li></ul>""", sec="Paper 2 · Mistakes"))

    # ---------- practice ----------
    C.append(card("pr1", "Practice", "Practice: calculations", "Practice", r"""
<h2>Practice · calculations</h2>
<button class="btn" type="button" data-revealall>Reveal all answers</button>
<div class="pq"><div class="qh"><span>Q1 · Tax</span><span class="mk">[4]</span></div>
<p class="qt">\(Q_d = 120 - 4P\), \(Q_s = -30 + 6P\). A $5 specific tax is imposed. Find the new price paid by consumers, the price kept by producers, the tax revenue and the deadweight loss.</p>
<div class="ans"><b>Pc = $18, Pp = $13, revenue $240, DWL $30</b>Before: \(P^* = 15, Q^* = 60\). With tax: \(120 - 4P = -60 + 6P \Rightarrow P_c = 18, Q = 48\). Consumers pay $3, producers $2. Revenue \(5 \times 48 = 240\). DWL \(\tfrac12 \times 5 \times 12 = 30\).</div></div>
<div class="pq"><div class="qh"><span>Q2 · Buffer stock band</span><span class="mk">[2]</span></div>
<p class="qt">\(Q_d = 140 - 10P\). The target band is $3.50–$4.50. A bad harvest gives 80m kg. What price would the market reach, and how much must the agency sell?</p>
<div class="ans"><b>$6; sell 15m kg</b>\(80 = 140 - 10P \Rightarrow P = 6 > 4.50\). At Pmax $4.50, \(Q_d = 95\), so release \(95 - 80 = 15\text{m kg}\).</div></div>
<div class="pq"><div class="qh"><span>Q3 · Subsidy</span><span class="mk">[1]</span></div>
<p class="qt">A $2 per unit subsidy is given on a good whose demand is perfectly price inelastic. By how much does the price paid by consumers fall?</p>
<div class="ans"><b>By the full $2</b>Inelastic demand side gets the whole benefit; producers' price is unchanged.</div></div>""", sec="Practice · Calculations"))

    C.append(card("pr2", "Practice", "Practice: Paper 1 style", "Practice", """
<h2>Practice · Paper 1 style</h2>
<button class="btn" type="button" data-revealall>Reveal all answers</button>
<div class="pq"><div class="qh"><span>Q4 · Max price</span><span class="mk">[1]</span></div>
<p class="qt">A maximum price is set for wheat flour below equilibrium. Which is <b>not</b> correct? A producers' revenue increases; B illegal sales may develop; C quantity supplied falls; D there is excess demand.</p>
<div class="ans"><b>A</b>Producers sell less at a lower price, so revenue falls.</div></div>
<div class="pq"><div class="qh"><span>Q5 · Explain</span><span class="mk">[4]</span></div>
<p class="qt">Explain why a maximum price on rental housing may lead to a larger shortage in the long run than in the short run.</p>
<div class="ans"><b>Answer</b>Shortage = Qd − Qs at the ceiling. In the short run supply of homes is inelastic (landlords can't quickly leave), so Qs falls little. In the long run supply is more elastic: landlords sell, convert or stop building, so Qs falls further and the shortage widens; quality also falls as maintenance is cut.</div></div>""", sec="Practice · Paper 1"))

    C.append(card("pr3", "Practice", "Practice: essay plans", "Practice", """
<h2>Practice · Paper 2 essays</h2>
<div class="pq"><div class="qh"><span>Q6 · Incidence</span><span class="mk">[8]</span></div>
<p class="qt">Using a diagram, explain the incidence of a specific tax, and consider why the burden on consumers may differ between cigarettes and restaurant meals.</p>
<div class="ans"><b>Plan</b>Define specific tax and incidence; diagram with Pc, P*, Pp, shaded shares. Cigarettes: addictive, few substitutes → inelastic → consumers bear most. Restaurant meals: many substitutes (home cooking) → elastic → producers bear most. Consider PES too and the time period. Conclude.</div></div>
<div class="pq"><div class="qh"><span>Q7 · Min price vs buffer stock</span><span class="mk">[12]</span></div>
<p class="qt">Assess whether a minimum price is the best way to raise and stabilise farmers' incomes.</p>
<div class="ans"><b>Plan</b>For min price: raises price and revenue (Pf × Qs if govt buys). Against: surplus, disposal costs, inefficiency, harms foreign farmers (CAP). Alternatives: buffer stock stabilises income with unit-elastic pricing and can recover costs; subsidies; quotas. Judge: min price raises income but not efficiently; buffer stock better for <i>stability</i> of storable crops if the floor is realistic; neither fixes low YED long-term.</div></div>""", sec="Practice · Paper 2"))

    C.append(card("sum", "Summary", "Formula & summary sheet", "Summary", r"""
<h2>Chapter 3 summary sheet</h2>
<div class="tw"><table>
<tr><td class="k">Specific tax t</td><td>New supply: replace \(P\) with \(P - t\). S shifts up in parallel</td></tr>
<tr><td class="k">Specific subsidy s</td><td>New supply: replace \(P\) with \(P + s\). S shifts down in parallel</td></tr>
<tr><td class="k">Tax revenue</td><td>\(t \times Q_t = (P_c - P_p) Q_t\)</td></tr>
<tr><td class="k">Subsidy cost</td><td>\(s \times Q_{sb} = (P_p - P_c) Q_{sb}\)</td></tr>
<tr><td class="k">Consumer incidence</td><td>Tax: \(P_c - P^*\). Subsidy: \(P^* - P_c\)</td></tr>
<tr><td class="k">Consumers' share</td><td>\(\dfrac{PES}{PES + |PED|}\): inelastic side bears/gets more</td></tr>
<tr><td class="k">DWL triangle</td><td>\(\tfrac12 \times \text{(price gap)} \times \Delta Q\)</td></tr>
<tr><td class="k">Max price</td><td>Below Pe → shortage \(Q_d - Q_s\), black market up to \(P_b\)</td></tr>
<tr><td class="k">Min price</td><td>Above Pe → surplus \(Q_s - Q_d\); govt cost \(P_f(Q_s - Q_d)\)</td></tr>
<tr><td class="k">Buffer stock (price)</td><td>Buy below Pmin, sell above Pmax, nothing inside band</td></tr>
<tr><td class="k">Buffer stock (income)</td><td>Target \(P = \dfrac{\text{income}}{Q}\) on unit-elastic curve</td></tr>
<tr><td class="k">Every essay</td><td>Failure → policy → diagram → stakeholders → depends on PED/PES, cost, time</td></tr>
</table></div>
<p class="lede" style="font-size:15px">Screenshot this card. Then open <b>Cards</b> or <b>Quiz</b> at the top.</p>""", sec="Summary"))

    figs = {"@FIG_TAX@": FIG_TAX, "@FIG_INC@": FIG_INC, "@FIG_SUB@": FIG_SUB, "@FIG_MAX@": FIG_MAX, "@FIG_RC@": FIG_RC,
            "@FIG_MIN@": FIG_MIN, "@FIG_MW@": FIG_MW, "@FIG_BUF@": FIG_BUF, "@FIG_YI@": FIG_YI}
    for c in C:
        for k, v in figs.items():
            c["body"] = c["body"].replace(k, v)
        c["body"] = c["body"].replace("\\\\(", "\\(").replace("\\\\)", "\\)").replace("\\\\dfrac", "\\dfrac").replace("\\\\times", "\\times")
    return C


FLASH = [
 ["3.1 Reasons", "Why does the free market fail to provide public goods?", "They are non-excludable, so consumers <b>free-ride</b>; no firm can make a profit, so there is <b>zero provision</b>."],
 ["3.1 Reasons", "Why are merit goods under-consumed?", "<b>Information failure</b>: consumers undervalue the benefits (and positive externalities are ignored)."],
 ["3.1 Reasons", "Four reasons for government intervention in markets?", "Public goods, merit goods, demerit goods, and prices seen as unacceptable (too high rents, too low farm prices)."],
 ["Indirect taxes", "Define an indirect tax.", "A tax on spending on goods and services, paid to the government by the seller, who may pass part on to consumers."],
 ["Indirect taxes", "Specific vs ad valorem tax: effect on the supply curve?", "Specific: fixed amount per unit → <b>parallel</b> upward shift. Ad valorem: % of price → supply <b>pivots</b>, gap widens at higher prices."],
 ["Indirect taxes", "Four reasons for indirect taxes?", "Raise revenue; cut consumption of demerit goods; switch spending from imports; redistribute income."],
 ["Indirect taxes", "Define tax incidence.", "How the tax burden is shared between consumers (\\(P_c - P^*\\)) and producers (\\(P^* - P_p\\))."],
 ["Indirect taxes", "When do consumers bear most of a tax?", "When demand is price <b>inelastic</b> (or supply is elastic)."],
 ["Indirect taxes", "Who bears a tax if supply is perfectly inelastic?", "Producers bear all of it; price to consumers doesn't change."],
 ["Indirect taxes", "Formula for tax revenue on a diagram?", "\\((P_c - P_p) \\times Q_t\\): tax per unit × new quantity."],
 ["Indirect taxes", "Why might a tax on a demerit good not create a welfare loss?", "Free-market output was already above the social optimum, so cutting it moves towards the efficient level."],
 ["Indirect taxes", "Four disadvantages of indirect taxes?", "Regressive; effectiveness/revenue depend on PED; deadweight loss; inflationary (also smuggling)."],
 ["Indirect taxes", "Why can a tax not both raise lots of revenue and cut consumption a lot?", "High revenue needs inelastic demand, but then quantity barely falls; big falls in consumption need elastic demand, giving little revenue."],
 ["Subsidies", "Define a subsidy (as in 9708).", "A payment by the government to producers, usually a fixed amount per unit of output, that lowers their costs."],
 ["Subsidies", "Five reasons for subsidies?", "Raise producers' incomes; make necessities affordable; encourage merit goods; support industry growth; encourage exports."],
 ["Subsidies", "Effect of a specific subsidy on the supply curve?", "Parallel shift <b>down/right</b> by the subsidy per unit."],
 ["Subsidies", "Cost of a subsidy to the government?", "\\((P_p - P_c) \\times Q_{sb}\\), subsidy per unit × new quantity."],
 ["Subsidies", "Why does a subsidy create a deadweight loss?", "Government spending exceeds the gains in CS + PS by a triangle, because output rises beyond the socially optimal Q* (over-allocation)."],
 ["Subsidies", "Who gets most of a subsidy?", "The less price-elastic side: inelastic demand → consumers; inelastic supply → producers."],
 ["Max price", "Define a maximum price.", "A legal upper limit on price, set below equilibrium; sellers may not charge more."],
 ["Max price", "Why must a maximum price be below Pe to have any effect?", "Above Pe the market clears at Pe anyway, so the ceiling is irrelevant."],
 ["Max price", "Five consequences of a maximum price?", "Shortage; non-price rationing (queues, coupons, favouritism); black markets; welfare loss; bigger shortage and lower quality in the long run."],
 ["Max price", "What is the black-market price under a ceiling?", "The price on the demand curve at Qs: what buyers are willing to pay for the limited quantity."],
 ["Max price", "Why is the shortage larger in the long run (rent control)?", "Supply becomes more price elastic, so landlords withdraw more homes at the low rent."],
 ["Max price", "Two ways to remove a shortage under a ceiling?", "Shift supply right (subsidy, state production, release stocks) or shift demand left (cheaper substitutes)."],
 ["Max price", "Which stakeholders gain and lose from a maximum price?", "Consumers who buy gain; unsatisfied consumers, producers and workers lose; government gains popularity, little budget cost."],
 ["Min price", "Define a minimum price.", "A legal lower limit on price, set above equilibrium; sellers may not charge less."],
 ["Min price", "Two main uses of a price floor?", "Price support for farmers (product market) and the minimum wage (labour market)."],
 ["Min price", "Why are farm incomes unstable and low?", "Unstable: low PED and PES with weather shocks. Low: low YED for food."],
 ["Min price", "Three ways to dispose of a surplus from a price floor?", "Store it; export it with a subsidy; give it as aid. All costly or harmful."],
 ["Min price", "Government cost of holding a price floor by buying the surplus?", "\\(P_f \\times (Q_s - Q_d)\\), plus storage or export costs."],
 ["Min price", "Name two other ways to maintain a minimum price.", "Production quotas to limit supply; raise demand by advertising or restricting imports."],
 ["Min price", "Effect of a minimum wage above equilibrium?", "Employment falls, labour supplied rises: unemployment = labour supplied − labour demanded."],
 ["Direct provision", "Define direct provision.", "The government itself produces and supplies a good or service, usually free or below cost, financed by taxes."],
 ["Direct provision", "Direct vs indirect provision?", "Direct: government produces it (state schools). Indirect: government pays a private firm to supply it."],
 ["Direct provision", "Three challenges of direct provision?", "Inefficiency (no profit motive), high cost/opportunity cost, political interference (also excess demand at zero price)."],
 ["Buffer stocks", "Define a buffer stock scheme.", "A scheme that stabilises a commodity's price by buying and storing it when supply is plentiful and selling when it is scarce."],
 ["Buffer stocks", "Price-band buffer stock: what happens in a good harvest?", "Price would fall below Pmin, so the agency buys the excess at Pmin and stores it."],
 ["Buffer stocks", "How does an income-stabilising buffer stock set price?", "Along a <b>unit-elastic</b> curve Y, where P × Q is constant: target P = income ÷ output."],
 ["Buffer stocks", "Main reasons buffer stocks fail?", "Storage costs, perishable goods, floor set too high so stocks pile up and funds run out (tin, 1985), run of bad harvests."],
]

QUIZ = [
 {"s": "Tax", "q": "A specific tax is imposed. The supply curve shifts from S to S1, which lie a vertical distance WT apart at the new quantity. What does WT represent?", "o": ["The rise in price paid by consumers", "The tax per unit", "The fall in price received by producers", "The total tax revenue"], "c": 1, "e": "The vertical gap between S and S + tax is the tax per unit."},
 {"s": "Tax", "q": "Demand for a good is perfectly price inelastic. A $3 specific tax is imposed. What happens to the price paid by consumers?", "o": ["It rises by $3", "It rises by less than $3", "It does not change", "It falls by $3"], "c": 0, "e": "With perfectly inelastic demand, consumers bear the whole tax."},
 {"s": "Tax", "q": "Which is most likely to make consumers bear the largest share of a specific tax?", "o": ["Elastic demand, inelastic supply", "Inelastic demand, elastic supply", "Elastic demand, elastic supply", "Unit elastic demand"], "c": 1, "e": "The less responsive side pays more: inelastic demand plus elastic supply."},
 {"s": "Tax", "q": "Qd = 100 − 10P, Qs = −20 + 20P. A $1.50 tax is imposed. What is the tax revenue?", "o": ["$60", "$75", "$90", "$7.50"], "c": 1, "e": "New Q = 50, so revenue = 1.5 × 50 = $75. $7.50 is the DWL."},
 {"s": "Tax", "q": "An ad valorem tax differs from a specific tax because…", "o": ["it shifts demand, not supply", "the tax per unit rises as price rises", "it is paid only by consumers", "it causes a parallel shift of supply"], "c": 1, "e": "It's a percentage of price, so the supply curve pivots and the gap widens."},
 {"s": "Tax", "q": "Why is an indirect tax on cigarettes likely to raise much revenue but cut smoking only a little?", "o": ["Demand is price elastic", "Demand is price inelastic", "Supply is perfectly elastic", "Cigarettes are an inferior good"], "c": 1, "e": "Low PED: quantity falls little, so the tax base (and revenue) stays large."},
 {"s": "Subsidy", "q": "A specific subsidy is given to producers. Which is correct?", "o": ["The price paid by consumers falls by the full subsidy", "The price received by producers rises and the price paid by consumers falls", "Demand shifts to the right", "Quantity falls"], "c": 1, "e": "Supply shifts down: Pc falls, Pp = Pc + s rises, quantity rises."},
 {"s": "Subsidy", "q": "With a subsidy, how is the cost to the government shown?", "o": ["(Pp − P*) × Q*", "(Pp − Pc) × Qsb", "Pc × Qsb", "(P* − Pc) × Q*"], "c": 1, "e": "Subsidy per unit (Pp − Pc) times the new quantity Qsb."},
 {"s": "Subsidy", "q": "Supply of a subsidised good is perfectly price inelastic. Who gains from the subsidy?", "o": ["Consumers only", "Producers only", "Both equally", "Neither"], "c": 1, "e": "Quantity can't change, so the price to consumers stays put and producers keep the whole subsidy."},
 {"s": "Subsidy", "q": "Why does a subsidy on a good in an efficient market cause a welfare loss?", "o": ["Consumers pay more", "Output rises above the socially optimal level", "Producers' revenue falls", "Demand falls"], "c": 1, "e": "Government cost exceeds CS + PS gains by a triangle from over-production."},
 {"s": "Max price", "q": "The government fixes a maximum price below equilibrium. What would happen?", "o": ["A surplus develops", "Consumers are rationed to the quantity supplied", "Market equilibrium quantity is traded", "Supply increases"], "c": 1, "e": "Only Qs is supplied, so consumers can only get Qs between them: rationing."},
 {"s": "Max price", "q": "After a maximum price on wheat flour below equilibrium, which is NOT correct?", "o": ["Producers' revenue increases", "Illegal sales may occur", "Quantity supplied falls", "There is excess demand"], "c": 0, "e": "Lower price and lower quantity sold: revenue falls."},
 {"s": "Max price", "q": "A maximum price is set above the equilibrium price. What is the effect?", "o": ["Shortage", "Surplus", "No effect", "Black market"], "c": 2, "e": "The market clears below the ceiling, so it has no effect."},
 {"s": "Max price", "q": "Which policy would remove a shortage caused by a maximum price while keeping the price low?", "o": ["An indirect tax on producers", "A subsidy to producers", "A minimum price", "Raising the maximum price above Pe"], "c": 1, "e": "A subsidy shifts S right until it meets D at the ceiling. D removes the policy."},
 {"s": "Min price", "q": "A minimum price is set above equilibrium for a crop and the government buys the surplus. What happens to farmers' total revenue?", "o": ["Falls", "Rises to Pf × Qs", "Rises to Pf × Qd", "Unchanged"], "c": 1, "e": "They sell all they produce (Qs) at Pf, with the government buying Qs − Qd."},
 {"s": "Min price", "q": "A national minimum wage is set above the equilibrium wage. What is the likely result?", "o": ["A shortage of labour", "Unemployment", "Higher employment", "No change"], "c": 1, "e": "Labour supplied exceeds labour demanded: a surplus of labour, i.e. unemployment."},
 {"s": "Min price", "q": "Which is a way of holding a minimum price WITHOUT the government buying a surplus?", "o": ["Production quotas", "A subsidy to producers", "Releasing buffer stocks", "A maximum price"], "c": 0, "e": "Quotas cap supply at the quantity demanded at the floor."},
 {"s": "Direct provision", "q": "Why is direct provision the main way governments supply street lighting?", "o": ["It is a merit good", "It is non-excludable so free riders stop private provision", "It has inelastic demand", "It is an inferior good"], "c": 1, "e": "Public good: free-rider problem → zero private provision."},
 {"s": "Buffer stocks", "q": "Under a price-band buffer stock, a good harvest pushes the market price below the minimum. The agency…", "o": ["sells from its stock", "buys the excess and stores it", "imposes a tax", "does nothing"], "c": 1, "e": "Buying shifts demand right and lifts price back to the floor."},
 {"s": "Buffer stocks", "q": "To stabilise farm incomes, the agency sets price along a demand curve with PED of…", "o": ["0", "−1", "−∞", "+1"], "c": 1, "e": "Unit elasticity keeps total revenue P × Q constant."},
]


def write():
    meta = {"title": "Government Intervention Deck", "short": "Econ Ch3", "bar": "Government intervention",
            "code": "9708 · AS Chapter 3", "key": "deck-9708-ch3"}
    out = engine.render(meta, build(), FLASH, QUIZ, math=True)
    (HERE / "deck-econ-ch3.html").write_text(out, encoding="utf8")
    print("ch3", len(out), "bytes,", len(build()), "cards,", len(FLASH), "flashcards,", len(QUIZ), "quiz")


if __name__ == "__main__":
    write()
