# Monthly vs annual break-even calculator (linkable asset). Prices: data/pricing.json, checked Oct 15, 2026.
import math, statistics, html as H
SRC={r[0]:r[7] for r in P}
REF={r[0]:r[5] for r in P}
# key, plan, monthly price, first-year annual total, renewal annual total, how the annual price is shown, note
PLANS=[
("coursera","Coursera Plus",59,199,399,"$199 first year, renews at $399","Offer read 29 Dec 2026, ends 2 Feb 2027. Annual plan has a 14-day money-back guarantee."),
("codecademy","Codecademy Plus",29.99,179.88,179.88,"$14.99/mo billed annually",""),
("codecademy","Codecademy Pro",39.99,239.88,239.88,"$19.99/mo billed annually",""),
("datacamp","DataCamp Premium",35,330,330,"$27.50/mo billed annually","Read 29 Dec 2026. Pricing page showed $35 monthly, $28 a month billed annually, and Save $90 with Yearly. $330 is $27.50 times 12, and $420 minus $90."),
("great-courses-plus","Great Courses Plus",20,150,150,"$150/yr","US plans data, 29 Dec 2026: $20 monthly or $150 annually, after a 7-day trial for eligible new customers."),
("pluralsight","Pluralsight Core Tech",30,252,252,"$21/mo billed yearly","No refunds on individual subscriptions."),
("pluralsight","Pluralsight Complete",55,468,468,"$39/mo billed yearly","No refunds on individual subscriptions."),
("babbel","Babbel (1-month vs 12-month)",17.95,107.40,107.40,"$107.40/yr","The $17.95 one-month price is from 15 Oct 2026. On 20 Nov Babbel's review page still listed $107.40 for 12 months, $80.70 for 6 months and $299.99 lifetime. The checkout did not show the one-month total without JavaScript."),
("rosetta-stone","Rosetta Stone",19.99,159,159,"$159/yr","Re-read on the plans page 20 Nov 2026: $19.99 billed monthly or $159 billed yearly, all 25 languages."),
("domestika","Domestika Plus",33.90,59.88,329,"$59.88 first year, renews at $329","Re-read 29 Dec 2026. The Plus page showed $4.99 a month, $59.88 for the first year, then renewal at $329."),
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
        checked="2026-12-29" if k in ("coursera","datacamp","domestika","great-courses-plus") else "2026-10-15"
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
<div class="tw"><table><caption>Monthly vs annual billing on {len(PLANS)} online learning plans (US prices; Coursera, DataCamp, Domestika and Great Courses Plus re-read December 29, 2026)</caption>
<tr><th scope="col">Plan</th><th scope="col">Monthly</th><th scope="col">Annual (first year)</th><th scope="col">Annual, per month</th><th scope="col">Annual pays off from</th><th scope="col">Saving over 12 months</th><th scope="col">Source</th></tr>{"".join(rows)}</table></div>
<p><a href="coursegauge-annual-vs-monthly.csv" download>Download the data (CSV)</a> · Free to cite with a link to this page (CC BY 4.0).</p>
<h2>What the numbers show</h2>
<ul><li>The quickest payback is on introductory annual offers. Coursera Plus at $199 for the first year beats $59 a month from month {be(59,199)}. Domestika's $59.88 first year beats $33.90 a month from month {be(33.90,59.88)}. Both renew higher: Coursera at $399, which needs {be(59,399)} months, and Domestika at $329, which needs {be(33.90,329)} months.</li>
<li>DataCamp, re-read on 29 Dec 2026, had no sale strikethrough. At $35 a month and a $330 annual total, annual billing pays off from month {be(35,330)}.</li>
<li>Codecademy prices annual billing at about half the monthly rate, so annual wins from 6 months of use. Babbel's one-month price in this table is the 15 Oct 2026 figure; the 12-month total was still $107.40 on Babbel's review page on 20 Nov 2026.</li>
<li>Brilliant is left out of this table. On 29 Dec 2026 its subscribe page showed different US prices on different loads, so a single monthly and annual pair would be a guess.</li></ul>
<h2>Before you pay for a year up front</h2>
<ul><li><strong>Check the refund terms.</strong> Some annual plans are non-refundable once the trial ends (for example Pluralsight individual plans), while Coursera Plus annual has a 14-day money-back guarantee. See every policy in the <a href="../pricing-tracker/index.html">price and free-trial tracker</a>.</li>
<li><strong>Use the free trial to test your habit.</strong> If you are not using a trial most days, the monthly plan, or a free option, is probably the safer bet. Our <a href="../compare/best-free-online-course-platforms.html">guide to free course platforms</a> covers the no-cost alternatives.</li>
<li><strong>Watch renewal prices.</strong> Introductory annual prices can jump at renewal. Set a reminder a week before the renewal date.</li>
<li><strong>Prices vary.</strong> These are US list prices. Taxes, app-store billing and regional pricing change the totals, so confirm on the official page before buying.</li></ul>
<h2>Method</h2><p>Monthly price and annual total come from each platform's official pricing page. Coursera Plus, DataCamp, Domestika and Great Courses Plus were re-read on 29 Dec 2026. Other rows keep their earlier check dates, shown in the CSV. Where a platform shows annual billing as a per-month figure, the note says whether we multiplied it by 12. DataCamp's $330 annual total is $27.50 times 12 from the Premium plan page, and it matches the pricing page's Save $90 with Yearly against $35 a month. "Annual pays off from" is the smallest whole number of months for which paying monthly costs at least as much as one year of annual billing. For an introductory first year, that break-even uses the first-year total. Platforms that only sell annual memberships, or whose US price was not stable on the day we checked, are left out rather than estimated. The calculator runs entirely in your browser and stores nothing.</p>
<p>Related guides: <a href="../guides/coursera-plus-cost.html">Coursera Plus cost</a> · <a href="../guides/free-trial-and-refund-rules.html">free trials and refunds</a>.</p>
<p>Related: <a href="../compare/codecademy-vs-datacamp.html">Codecademy vs DataCamp</a> · <a href="../compare/coursera-vs-udemy.html">Coursera vs Udemy</a> · <a href="../compare/best-language-learning-apps.html">Best language learning apps</a> · <a href="../quiz/index.html">Platform quiz</a></p>
{js}"""
app={"@context":"https://schema.org","@type":"WebApplication","name":"CourseGauge monthly vs annual course subscription calculator","url":f"{BASE}/subscription-calculator/","applicationCategory":"FinanceApplication","operatingSystem":"Any","isAccessibleForFree":True,"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"creator":{"@type":"Organization","name":"CourseGauge"},"dateModified":"2026-12-29"}
CALC_FAQ=[
("Is an annual online course subscription worth it?",f"Only if you will keep learning most of the year. On the {len(PLANS)} plans we compared, annual billing costs the same or less than monthly once you use it for {lo} to {hi} months in a year (median {med:g} months). Below that, paying monthly and cancelling is cheaper."),
("How do I work out the break-even month myself?",f"Divide the annual price by the monthly price and round up. For the Coursera Plus first-year offer, $199 divided by $59 a month is about 3.4, so that first year is cheaper from month {be(59,199)}. At the $399 renewal, annual is cheaper from month {be(59,399)}."),
("Can I get a refund on an annual plan?",'It depends on the platform. Coursera Plus annual has a 14-day money-back guarantee, while Pluralsight individual plans are not refundable. Check every policy in our <a href="../pricing-tracker/">price and free-trial tracker</a> before paying for a year.'),
("Do introductory annual prices last?",f"Not always. Domestika Plus, re-read on 29 Dec 2026, costs $59.88 in the first year and renews at $329, which moves break-even from {be(33.90,59.88)} months to {be(33.90,329)}. Coursera Plus renews at $399 after a $199 first year. Check the renewal line before you buy."),
]
page("subscription-calculator/index.html","Monthly vs Annual Course Subscription Calculator",f"When does an annual course plan pay off? Break-even months ({lo} to {hi}) for Coursera Plus, Codecademy, DataCamp and more, with a free calculator.",body,app,crumbs=[("Calculator",None)],faq=CALC_FAQ,modified="2026-12-29")
LASTMOD[f"{BASE}/subscription-calculator/"]="2026-12-29"  # Dec 29: Coursera, DataCamp, Domestika and Great Courses prices replaced
