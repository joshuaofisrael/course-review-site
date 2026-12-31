import csv,html as H
P=json.load(open("data/pricing.json"))
COLS=["Monthly","Annual","Free trial","Free tier","Refund / money-back","Certificate"]
SEE="see official pricing"
META=lambda r:r[8] if len(r)>8 else {}
CHK=lambda r:META(r).get("checked","2026-10-15")
TRK_MOD=max(CHK(r) for r in P)
os.makedirs("pricing-tracker",exist_ok=True)
with open("pricing-tracker/coursegauge-pricing-tracker.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["Platform"]+COLS+["Source","Last checked","Notes"])
    for row in P: w.writerow([R[row[0]]["name"]]+[SEE if x=="SEE" else x for x in row[1:7]]+[row[7],CHK(row),META(row).get("note","")])
def cell(x,src): return f'<a href="{src}" rel="nofollow noopener">{SEE}</a>' if x=="SEE" else H.escape(x)
rows="".join(f'<tr><th scope="row"><a href="{r[7]}" rel="nofollow noopener">{R[r[0]]["name"]}</a></th>'+"".join(f"<td>{cell(x,r[7])}</td>" for x in r[1:7])+f'<td><a href="{r[7]}" rel="nofollow noopener">Source</a><br><small>Checked {CHK(r)}</small></td></tr>' for r in P)
UPD=[r for r in P if len(r)>8]
upd_html=('<h2>Recent updates</h2><ul>'+"".join(f'<li>{H.escape(R[r[0]]["name"])}: {H.escape(META(r)["note"])} <a href="{META(r)["link"][1]}" rel="nofollow noopener">{H.escape(META(r)["link"][0])}</a>.</li>' for r in UPD)+'</ul>') if UPD else ""
body=f"""<h1>Online course platform price and free-trial tracker</h1>
<p><strong>Note:</strong> {BRAND}'s main product is now the <a href="../certifications/">professional certification lookup</a>. This tracker stays at its URL as a sourced archive of course-platform list prices.</p>
<p><strong>Short answer:</strong> the cheapest ways to learn on these platforms are fully free options (Khan Academy, Alison, edX audit, Duolingo's free tier). Among paid subscriptions, annual billing is almost always cheaper per month than monthly billing. Prices below are US list prices taken from each platform's official pages.</p>
<p><a href="coursegauge-pricing-tracker.csv" download>Download the data (CSV)</a> · Free to cite with a link to this page.</p>
<div class="tw"><table><caption>Plan prices, trials, free tiers, refunds and certificates for 20 platforms (US, checked October 15, 2026; rows re-checked since show their own date)</caption><tr><th scope="col">Platform</th>{"".join(f'<th scope="col">{c}</th>' for c in COLS)}<th scope="col">Source</th></tr>{rows}</table></div>
{upd_html}
<h2>Method</h2><p>Each figure was read on the platform's own pricing page, plan page or help centre on the date shown. Where we could not confirm a figure on an official page, we show "see official pricing" with a link instead of estimating.</p>
<p>Looking for exam vouchers and renewal rules instead? Open the <a href="../certifications/">certification lookups</a>.</p>
<p>Found an outdated figure? <a href="../contact.html">Tell us</a>.</p>"""
N_=lambda k:R[k]["name"]
TRACKER_FAQ=[
("Is this still CourseGauge's main product?",'No. The main product is the <a href="../certifications/">professional certification lookup</a>. This page remains as a sourced archive of course-platform prices.'),
("Which platforms in this table are free?",f'{N_("khan-academy")} is free in full. {N_("alison")} courses are free to study, with paid certificates optional. {N_("edx")} has an audit path on many courses. Confirm on each official source link in the table.'),
("Is it cheaper to pay monthly or annually?",'Annual billing is usually cheaper per month, but only pays off if you keep learning long enough. Our <a href="../subscription-calculator/">monthly vs annual calculator</a> shows the break-even month for each plan.'),
("Where do certification exam fees live now?",'On each credential page under <a href="../certifications/">Certifications</a>, in the cost row of the standard table.'),
]
ds={"@context":"https://schema.org","@type":"Dataset","name":"CourseGauge online course platform price and free-trial tracker","description":"US list prices, free trials, free tiers, refund policies and certificate availability for 20 online learning platforms, each with an official source link.","url":f"{BASE}/pricing-tracker/","dateModified":TRK_MOD,"license":"https://creativecommons.org/licenses/by/4.0/","creator":{"@type":"Organization","name":"CourseGauge"},"isAccessibleForFree":True,"distribution":[{"@type":"DataDownload","encodingFormat":"text/csv","contentUrl":f"{BASE}/pricing-tracker/coursegauge-pricing-tracker.csv"}]}
page("pricing-tracker/index.html","Online Course Price and Free-Trial Tracker 2026","Archived US list prices, free trials, refund policies and certificates for 20 online course platforms, each with an official source and check date.",body,ds,crumbs=[("Price tracker",None)],faq=TRACKER_FAQ)
Q=[("field","Which field are you aiming at?",[("it","IT support / help desk"),("sec","Cybersecurity"),("cloud","Cloud / AWS"),("pm","Project management"),("acct","Accounting / CPA path"),("tefl","Teaching English")]),
("stage","Where are you starting?",[("new","New to the field"),("some","Some related experience"),("exp","Experienced, need the credential")]),
("budget","Exam budget comfort?",[("low","Keep voucher cost as low as practical"),("mid","Mid-range professional exam fees are fine"),("high","License / multi-section path is expected")]),
("renew","Do you need a clear renewal path?",[("yes","Yes, I want published renewal rules"),("later","I'll worry about renewal later")]),
("priority","What do you want to check first?",[("cost","Cost / voucher price"),("format","Exam format and length"),("pass","Passing score"),("prereq","Prerequisites")])]
qs="".join(f'<fieldset><legend>{i+1}. {t}</legend>'+"".join(f'<label><input type="radio" name="{k}" value="{v}" required> {l}</label><br>' for v,l in o)+'</fieldset>' for i,(k,t,o) in enumerate(Q))
names={k:v["name"] for k,v in CERTS.items()}
quizjs="""<script>
const N=%s;
const S={
"comptia-a-plus":{field:{it:4},stage:{new:3,some:2},budget:{low:2,mid:2},renew:{yes:1,later:1},priority:{cost:2,format:2,pass:2,prereq:1},why:"entry-level IT support credential with two Core exams"},
"comptia-security-plus":{field:{sec:4,it:1},stage:{some:3,exp:2,new:1},budget:{mid:2},renew:{yes:1,later:1},priority:{format:2,pass:2,prereq:2},why:"core cybersecurity certification from CompTIA"},
"aws-cloud-practitioner":{field:{cloud:4},stage:{new:3,some:2},budget:{low:3,mid:1},renew:{yes:2},priority:{cost:2,format:2},why:"foundational AWS certification with a published USD price"},
"aws-solutions-architect-associate":{field:{cloud:4},stage:{some:3,exp:3,new:1},budget:{mid:2},renew:{yes:2},priority:{format:2,prereq:2,cost:1},why:"associate-level AWS architecture exam"},
"pmp":{field:{pm:4},stage:{exp:3,some:2},budget:{mid:2,high:1},renew:{yes:3},priority:{prereq:3,format:2},why:"PMI project leadership credential with published PDU renewal"},
"cpa-exam":{field:{acct:4},stage:{some:2,exp:2,new:1},budget:{high:3},renew:{yes:2,later:1},priority:{format:2,cost:2,prereq:2},why:"Uniform CPA Examination sections and jurisdiction-based fees"},
"cambridge-celta":{field:{tefl:4},stage:{new:3,some:2},budget:{mid:2},renew:{later:2,yes:1},priority:{format:2,prereq:1},why:"Cambridge English initial teaching qualification (TEFL pathway)"}};
document.getElementById('quiz').addEventListener('submit',e=>{e.preventDefault();const f=new FormData(e.target);const a={};for(const[k,v]of f)a[k]=v;
const sc=Object.entries(S).map(([k,s])=>{let t=0;for(const q in a){t+=(s[q]&&s[q][a[q]])||0}return[k,t]}).sort((x,y)=>y[1]-x[1]).filter(x=>x[1]>0).slice(0,3);
const out=document.getElementById('result');out.innerHTML='<h2>Your matches</h2>'+(sc.length?'<ol>'+sc.map(([k])=>`<li><a href="../certifications/${k}/">${N[k]}</a>: ${S[k].why}.</li>`).join('')+'</ol>':'<p>No strong match. Browse <a href="../certifications/">all certification lookups</a>.</p>')+'<p>Each page uses the same cost / format / passing score / prerequisites / renewal table.</p>';out.focus();});
</script>"""%json.dumps(names)
nos='<noscript><h2>Quick guide without JavaScript</h2><ul><li>IT support: <a href="../certifications/comptia-a-plus/">CompTIA A+</a></li><li>Cybersecurity: <a href="../certifications/comptia-security-plus/">CompTIA Security+</a></li><li>Cloud: <a href="../certifications/aws-cloud-practitioner/">AWS Cloud Practitioner</a>, <a href="../certifications/aws-solutions-architect-associate/">Solutions Architect Associate</a></li><li>Project management: <a href="../certifications/pmp/">PMP</a></li><li>Accounting: <a href="../certifications/cpa-exam/">CPA Exam</a></li><li>Teaching English: <a href="../certifications/cambridge-celta/">Cambridge CELTA</a></li></ul></noscript>'
body=f"""<h1>Which certification should you look up?</h1><p>Answer five questions to get one to three certification pages. Your answers stay in your browser: nothing is stored or sent. See also <a href="../about.html">how we research</a> and recent <a href="../news/">news notes</a>.</p>
<form id="quiz">{qs}<p><button type="submit">Show my matches</button></p></form><div id="result" tabindex="-1" aria-live="polite"></div>{nos}{quizjs}
<p><small>Matches are editorial pointers to our sourced lookup pages, not a guarantee you will pass or qualify.</small></p>"""
page("quiz/index.html","Which Certification Should You Look Up? Quiz","Five quick questions to match you with CourseGauge certification lookup pages for CompTIA, AWS, PMP, CPA Exam and Cambridge CELTA.",body,crumbs=[("Quiz",None)])
