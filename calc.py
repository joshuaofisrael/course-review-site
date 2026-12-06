# Monthly vs annual break-even calculator (linkable asset). Prices: data/pricing.json, checked Oct 15, 2026.
import math, statistics, html as H
SRC={r[0]:r[7] for r in P}
REF={r[0]:r[5] for r in P}
# Only plans whose monthly price AND annual total were both confirmed within 30 days.
# Left out, with the reason in the page text: Coursera Plus (no annual total on 6 Dec 2026),
# Pluralsight (schema and the visible promo cards did not match), DataCamp (monthly figure is the 15 Oct number),
# Babbel (one month price not reconfirmed), Brilliant Family (monthly price not reprinted).
# key, plan, monthly price, first-year annual total, renewal annual total, how the annual price is shown, note
PLANS=[
("codecademy","Codecademy Plus",29.99,179.88,179.88,"$14.99 a month billed annually","Confirmed on the pricing page 21 November 2026."),
("codecademy","Codecademy Pro",39.99,239.88,239.88,"$19.99 a month billed annually","Confirmed on the pricing page 21 November 2026."),
("brilliant","Brilliant Individual",30,240,240,"$20 a month billed annually","List prices read 20 November 2026. That page also showed a Black Friday display, which is not used here."),
("rosetta-stone","Rosetta Stone",19.99,159,159,"$159 a year","Read on the plans page 20 November 2026: $19.99 a month or $159 a year, all 25 languages."),
("domestika","Domestika Plus",33.90,246.75,329,"$246.75 the first year, renews at $329","Read 21 November 2026. Renewal at $329 needs 10 months."),
]
def be(m,a): return math.ceil(a/m-1e-9)
rows=[];bes=[];data=[]
for k,name,m,a,ren,shown,note in PLANS:
    b=be(m,a); bes.append(b); save=12*m-a; pct=round(100*save/(12*m))
    rows.append(f'<tr><th scope="row"><a href="../reviews/{k}.html">{name}</a></th><td>${m:,.2f}</td><td>${a:,.2f}<br><small>{H.escape(shown)}</small></td><td>${a/12:,.2f}</td><td><strong>{b} months</strong></td><td>${save:,.2f} ({pct}%)</td><td><a href="{SRC[k]}" rel="nofollow noopener">Official page</a>{"<br><small>"+H.escape(note)+"</small>" if note else ""}</td></tr>')
    data.append({"k":k,"n":name,"m":m,"a":a,"r":ren})
lo,hi,med=min(bes),max(bes),statistics.median(bes)
os.makedirs("subscription-calculator",exist_ok=True)
pcts=[round(100*(12*m-a)/(12*m)) for k,name,m,a,ren,shown,note in PLANS]
with open("subscription-calculator/coursegauge-annual-vs-monthly.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["Plan","Monthly price (USD)","Annual total first year (USD)","Annual renewal (USD)","Break-even months","12-month saving (USD)","Source","Prices checked"])
    for (k,name,m,a,ren,shown,note),b in zip(PLANS,bes):
        checked={"codecademy":"2026-11-21","brilliant":"2026-11-20","rosetta-stone":"2026-11-20","domestika":"2026-11-21"}[k]
        w.writerow([name,f"{m:.2f}",f"{a:.2f}",f"{ren:.2f}",b,f"{12*m-a:.2f}",SRC[k],checked])
opts="".join(f'<option value="{i}">{H.escape(d["n"])}</option>' for i,d in enumerate(data))+'<option value="custom">Another plan (enter prices)</option>'
js="""<script>
const D=%s;
const f=document.getElementById('calc'),o=document.getElementById('calcout'),c=document.getElementById('custom');
function money(x){return '$'+x.toFixed(2)}
function upd(){const sel=f.plan.value;c.hidden=sel!=='custom';let p;
if(sel==='custom'){const m=parseFloat(f.cm.value),a=parseFloat(f.ca.value);if(!(m>0&&a>0)){o.textContent='Enter a monthly price and an annual total to compare.';return}p={n:'This plan',m:m,a:a,r:a}}else p=D[+sel];
const n=Math.max(1,Math.min(36,parseInt(f.months.value)||1));
const monthly=p.m*n;const years=Math.ceil(n/12);const annual=p.a+(years-1)*p.r;const be=Math.ceil(p.a/p.m-1e-9);
const diff=Math.abs(monthly-annual);
let v=monthly<annual?`Pay monthly: it saves you ${money(diff)} over ${n} month${n>1?'s':''}.`:monthly>annual?`Choose annual: it saves you ${money(diff)} over ${n} month${n>1?'s':''}.`:'Both cost the same over this period.';
o.innerHTML=`<p><strong>${v}</strong></p><p>Monthly billing for ${n} month${n>1?'s':''}: ${money(monthly)}. Annual billing (${years} year${years>1?'s':''} paid up front): ${money(annual)}. For ${p.n}, annual costs the same or less once you use it for <strong>${be} months</strong> or more in a year.</p>`;}
f.addEventListener('input',upd);f.addEventListener('submit',e=>{e.preventDefault();upd()});upd();
</script>"""%json.dumps(data)
body=f"""<h1>Monthly or annual? Online course subscription break-even calculator</h1>
<p><strong>Short answer:</strong> on the {len(PLANS)} popular plans below, an annual subscription costs the same or less than paying monthly once you would use it for {lo} to {hi} months in a year (median {med:g} months). If you expect to study for less than about {lo} months, pay monthly and cancel; if you will learn most of the year, annual billing saves about {min(pcts)}% to {max(pcts)}% over a full year.</p>
<form id="calc"><fieldset><legend>Your plan</legend>
<label for="plan">Plan</label><br><select id="plan" name="plan">{opts}</select><br>
<div id="custom" hidden><label for="cm">Monthly price ($)</label> <input id="cm" name="cm" type="number" min="0" step="0.01" inputmode="decimal"> <label for="ca">Annual total ($)</label> <input id="ca" name="ca" type="number" min="0" step="0.01" inputmode="decimal"></div>
<label for="months">How many months will you actually use it?</label><br><input id="months" name="months" type="number" min="1" max="36" value="6" inputmode="numeric"></fieldset>
<p><button type="submit">Compare</button></p></form>
<div id="calcout" aria-live="polite"><noscript><p>The calculator needs JavaScript. The table below shows the break-even month for every plan.</p></noscript></div>
<div class="tw"><table><caption>Monthly vs annual billing on {len(PLANS)} online learning plans whose monthly price and annual total were both confirmed within the last 30 days</caption>
<tr><th scope="col">Plan</th><th scope="col">Monthly</th><th scope="col">Annual (first year)</th><th scope="col">Annual, per month</th><th scope="col">Annual pays off from</th><th scope="col">Saving over 12 months</th><th scope="col">Source</th></tr>{"".join(rows)}</table></div>
<p><a href="coursegauge-annual-vs-monthly.csv" download>Download the data (CSV)</a> · Free to cite with a link to this page (CC BY 4.0).</p>
<h2>What the numbers show</h2>
<ul><li>Codecademy prices annual billing at about half the monthly rate, so annual wins from {be(29.99,179.88)} months of use on both Plus and Pro.</li>
<li>Domestika's first year price pays off within {be(33.90,246.75)} months. It renews at $329, which needs {be(33.90,329)} months. That renewal figure is from the 21 November 2026 read.</li>
<li>Brilliant Individual and Rosetta Stone need {be(30,240)} months. Their annual discount is smaller than Codecademy's.</li></ul>
<p>Left out until both a monthly price and an annual total are confirmed together: Coursera Plus, Pluralsight, DataCamp, Babbel, and Brilliant Family. On 6 December 2026 Coursera Plus showed $59 a month and did not print an annual total. Pluralsight's page schema and its visible promo cards did not match that day. DataCamp's monthly figure is the 15 October 2026 number. Babbel's one month price was not reconfirmed on 20 November 2026. Brilliant Family's monthly price was not reprinted on 20 November 2026.</p>
<h2>Before you pay for a year up front</h2>
<ul><li><strong>Check the refund terms.</strong> Refund wording is in the <a href="../pricing-tracker/index.html">price and free-trial tracker</a>, with the date it was checked. If that source is older than 30 days, the tracker does not repeat the old wording as current.</li>
<li><strong>Use the free trial to test your habit.</strong> If you are not using a trial most days, the monthly plan, or a free option, is probably the safer bet. Our <a href="../compare/best-free-online-course-platforms.html">guide to free course platforms</a> covers the no-cost alternatives.</li>
<li><strong>Watch renewal prices.</strong> Introductory annual prices can jump at renewal. Set a reminder a week before the renewal date.</li>
<li><strong>Prices vary.</strong> These are US list prices. Taxes, app-store billing and regional pricing change the totals, so confirm on the official page before buying.</li></ul>
<h2>Method</h2><p>Monthly price and annual total come from each platform's official pricing page, through the price tracker. A plan is in this table only when both numbers were confirmed within 30 days. Where a platform shows annual billing as a per month figure, we multiplied it by 12. Annual pays off from is the smallest whole number of months for which paying monthly costs at least as much as one year of annual billing. Plans with only one of the two numbers, or with two amounts that do not agree, are named above and left out rather than estimated. The calculator runs entirely in your browser and stores nothing.</p>
<p>Related: <a href="../compare/codecademy-vs-datacamp.html">Codecademy vs DataCamp</a> · <a href="../compare/coursera-vs-udemy.html">Coursera vs Udemy</a> · <a href="../compare/best-language-learning-apps.html">Best language learning apps</a> · <a href="../quiz/index.html">Platform quiz</a></p>
{js}"""
app={"@context":"https://schema.org","@type":"WebApplication","name":"CourseGauge monthly vs annual course subscription calculator","url":f"{BASE}/subscription-calculator/","applicationCategory":"FinanceApplication","operatingSystem":"Any","isAccessibleForFree":True,"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"creator":{"@type":"Organization","name":"CourseGauge"},"dateModified":"2026-11-21"}
CALC_FAQ=[
("Is an annual online course subscription worth it?",f"Only if you will keep learning most of the year. On the {len(PLANS)} plans we compared, annual billing costs the same or less than monthly once you use it for {lo} to {hi} months in a year (median {med:g} months). Below that, paying monthly and cancelling is cheaper."),
("How do I work out the break-even month myself?",f"Divide the annual price by the monthly price and round up. For Codecademy Plus, $179.88 a year divided by $29.99 a month is 6, so annual is cheaper from month {be(29.99,179.88)}."),
("Can I get a refund on an annual plan?","It depends on the platform. Refund wording is in the price tracker with the date it was checked. If that source is older than 30 days, the old wording is not shown as current."),
("Do introductory annual prices last?",f"Not always. Domestika Plus, read on 21 November 2026, costs $246.75 in the first year and renews at $329, which moves break even from {be(33.90,246.75)} months to {be(33.90,329)}. Check the renewal price before you buy."),
]
page("subscription-calculator/index.html","Monthly vs Annual Course Subscription Calculator",f"When does an annual course plan pay off? Break even months ({lo} to {hi}) for Codecademy, Brilliant, Rosetta Stone and Domestika, with a free calculator.",body,app,crumbs=[("Calculator",None)],faq=CALC_FAQ,modified="2026-12-06")
LASTMOD[f"{BASE}/subscription-calculator/"]="2026-12-06"  # Dec 6: plans without two confirmed prices left out
