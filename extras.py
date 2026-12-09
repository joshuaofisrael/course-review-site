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
rows="".join(f'<tr><th scope="row"><a href="../reviews/{r[0]}.html">{R[r[0]]["name"]}</a></th>'+"".join(f"<td>{cell(x,r[7])}</td>" for x in r[1:7])+f'<td><a href="{r[7]}" rel="nofollow noopener">Source</a><br><small>Checked {CHK(r)}</small></td></tr>' for r in P)
UPD=[r for r in P if len(r)>8]
upd_html=('<h2>Recent updates</h2><ul>'+"".join(f'<li><a href="../reviews/{r[0]}.html">{R[r[0]]["name"]}</a>: {H.escape(META(r)["note"])} <a href="{META(r)["link"][1]}" rel="nofollow noopener">{H.escape(META(r)["link"][0])}</a>.</li>' for r in UPD)+'</ul>') if UPD else ""
body=f"""<h1>Online course platform price and free-trial tracker</h1>
<p><strong>Short answer:</strong> the cheapest ways to learn are fully free options (Khan Academy, Alison, edX audit, Duolingo's free tier). Among paid subscriptions, annual billing is almost always cheaper per month than monthly billing. Watch renewal prices and refund windows. Prices below are US list prices taken from each platform's official pages.</p>
<h2>How to read a row</h2>
<p>Each row is one platform and seven questions: the monthly bill, the annual bill, the trial, the free tier, the refund, the certificate, and the source. The date under the source is the check that applies to that row. Some rows were reopened after the first pass, and those dates differ on purpose. Do not average them into "the site was updated on one day."</p>
<p>"See official pricing" means the public page we fetched did not show a figure we could stand behind. The link is the next step, not a broken cell. A monthly column that says the plan is annual only, as with MasterClass, is also a real answer. A per month figure next to an annual plan is often the yearly charge divided by twelve for display. The review explains when we have confirmed that pattern, and the <a href="../subscription-calculator/">calculator</a> is where you compare a true monthly price with an annual total.</p>
<p>Promotional prices are labeled in the cell or in the recent updates list. When an offer has an end date, believe the date, not the headline. Refund text is shortened in the grid. The review has the conditions, including the cases where a trial refund is easy to miss. Certificates in this table are labels, not samples of the PDF. The <a href="../guides/what-online-course-certificates-mean.html">certificates guide</a> sorts completion files, verified tracks, and badges.</p>
<p>The CSV is the same grid for reuse with a link, under the Creative Commons terms stated on this page. Reusing a cell without its date and source makes it into a different claim. Corrections go through the <a href="../contact.html">contact page</a> with the official URL. The method section below the updates list is the short version of that rule.</p><p><a href="coursegauge-pricing-tracker.csv" download>Download the data (CSV)</a> · Free to cite with a link to this page.</p>
<div class="tw"><table><caption>Plan prices, trials, free tiers, refunds and certificates for 20 platforms (US, checked October 15, 2026; rows re-checked since show their own date)</caption><tr><th scope="col">Platform</th>{"".join(f'<th scope="col">{c}</th>' for c in COLS)}<th scope="col">Source</th></tr>{rows}</table></div>
{upd_html}
<h2>Method</h2><p>Each figure was read on the platform's own pricing page, plan page or help centre on the date shown. Where we could not confirm a figure on an official page, we show "see official pricing" with a link instead of estimating. Promotional prices are labelled. Prices vary by region, taxes and app-store billing. A script re-fetches every source and flags changes for us to review, so we re-check pages whenever they change.</p>
<p>Found an outdated figure? <a href="../contact.html">Tell us</a>.</p>"""
N_=lambda k:R[k]["name"]
TRACKER_FAQ=[
("Which online course platforms are completely free?",f'<a href="../reviews/khan-academy.html">{N_("khan-academy")}</a> is free in full. <a href="../reviews/alison.html">{N_("alison")}</a> courses are free to study and complete, with paid certificates optional. <a href="../reviews/edx.html">{N_("edx")}</a> lets you audit many courses for free (no graded work or certificate), and <a href="../reviews/duolingo.html">{N_("duolingo")}</a>, <a href="../reviews/codecademy.html">{N_("codecademy")}</a> (Basic) and <a href="../reviews/brilliant.html">{N_("brilliant")}</a> have free plans. <a href="../reviews/coursera.html">{N_("coursera")}</a> no longer offers free auditing: since August 2025 it gives a free preview of the first module of most courses. See our <a href="../compare/best-free-online-course-platforms.html">guide to free course platforms</a>.'),
("Which course platforms offer a free trial?",f'In our October 15, 2026 check: {N_("coursera")} Plus, {N_("skillshare")}, {N_("codecademy")} (card required) and {N_("teachable")} offered 7 days, and {N_("pluralsight")} offered 10 days. On 21 Nov 2026, {N_("codecademy")}\'s pricing page said "try for free" without a day count, {N_("great-courses-plus")} showed a $4.99 intro rather than a stated number of free days, and {N_("duolingo")}\'s Super article did not print a trial length. Trial offers change often, so check the linked official page before signing up.'),
("Which platforms give refunds?",f'{N_("masterclass")} and {N_("teachable")} advertise a 30-day money-back guarantee, and {N_("coursera")} Plus annual has a 14-day money-back guarantee. {N_("pluralsight")} individual plans, {N_("codecademy")} subscriptions and {N_("datacamp")} fees are generally non-refundable, so use the free trial or free tier first.'),
("Is it cheaper to pay monthly or annually?",'Annual billing is usually cheaper per month, but only pays off if you keep learning long enough. Our <a href="../subscription-calculator/">monthly vs annual calculator</a> shows the break-even month for each plan.'),
]
ds={"@context":"https://schema.org","@type":"Dataset","name":"CourseGauge online course platform price and free-trial tracker","description":"US list prices, free trials, free tiers, refund policies and certificate availability for 20 online learning platforms, each with an official source link.","url":f"{BASE}/pricing-tracker/","dateModified":TRK_MOD,"license":"https://creativecommons.org/licenses/by/4.0/","creator":{"@type":"Organization","name":"CourseGauge"},"isAccessibleForFree":True,"distribution":[{"@type":"DataDownload","encodingFormat":"text/csv","contentUrl":f"{BASE}/pricing-tracker/coursegauge-pricing-tracker.csv"}]}
page("pricing-tracker/index.html","Online Course Price and Free-Trial Tracker 2026","Current prices, free trials, refund policies and certificates for 20 online course platforms, each with an official source and check date.",body,ds,crumbs=[("Price tracker",None)],faq=TRACKER_FAQ)
Q=[("goal","What's your main goal?",[("career","Change or grow my career"),("hobby","Creative hobby or personal interest"),("school","School subjects or fundamentals"),("language","Learn a language"),("curious","Be inspired and learn broadly")]),
("budget","What's your budget?",[("free","Free only"),("low","Low, a few dollars a month"),("any","I'll pay for the right fit")]),
("format","How do you like to learn?",[("video","Watching video lessons"),("hands","Hands-on practice and projects"),("structured","Structured courses with graded work")]),
("cert","Do you need a certificate?",[("yes","Yes, one employers recognise"),("nice","Nice to have"),("no","No")]),
("subject","Which subject?",[("tech","Coding, data or IT"),("business","Business and soft skills"),("creative","Art, design or crafts"),("academic","Maths, science or humanities"),("lang","Languages")])]
qs="".join(f'<fieldset><legend>{i+1}. {t}</legend>'+"".join(f'<label><input type="radio" name="{k}" value="{v}" required> {l}</label><br>' for v,l in o)+'</fieldset>' for i,(k,t,o) in enumerate(Q))
names={k:v["name"] for k,v in R.items()}
quizjs="""<script>
const N=%s;
const S={
coursera:{goal:{career:3},cert:{yes:4,nice:1},format:{structured:3},subject:{business:2,tech:1,academic:1},budget:{any:1,low:1},why:"university and industry certificates with graded work"},
edx:{goal:{career:1,school:1},budget:{free:2,low:1},cert:{yes:2},format:{structured:2},subject:{academic:2},why:"free audit track with an optional paid verified certificate"},
udemy:{goal:{career:2},budget:{low:2},format:{video:2},cert:{no:1,nice:1},subject:{tech:2,business:1},why:"buy a single practical course and keep it"},
skillshare:{goal:{hobby:3},format:{hands:2,video:1},subject:{creative:3},cert:{no:1},why:"short project-based creative classes"},
domestika:{goal:{hobby:2},format:{hands:1,video:1},subject:{creative:3},why:"in-depth creative courses you can own"},
masterclass:{goal:{curious:4},format:{video:3},cert:{no:2},budget:{any:1},why:"polished lessons from famous practitioners"},
"great-courses-plus":{goal:{curious:3},format:{video:2},subject:{academic:2},cert:{no:1},why:"long-form lectures on history, science and more"},
codecademy:{goal:{career:2},format:{hands:3},subject:{tech:3},budget:{free:1,low:1},why:"interactive coding with a free Basic tier"},
datacamp:{goal:{career:2},format:{hands:2},subject:{tech:3},cert:{nice:1},why:"hands-on data and AI skills"},
pluralsight:{goal:{career:2},subject:{tech:3},cert:{yes:1},budget:{any:1},why:"tech skills, labs and certification prep"},
"linkedin-learning":{goal:{career:2},subject:{business:3},format:{video:1},cert:{nice:1},why:"business and software skills bundled with Premium"},
"khan-academy":{goal:{school:4},budget:{free:4},subject:{academic:3},cert:{no:1},why:"completely free, nonprofit fundamentals"},
brilliant:{goal:{school:2,curious:1},format:{hands:2},subject:{academic:2,tech:1},cert:{no:1},why:"interactive problem solving in maths and science"},
alison:{budget:{free:3},cert:{nice:2},goal:{career:1},why:"free courses with optional certificates"},
duolingo:{goal:{language:3},budget:{free:3,low:1},subject:{lang:3},why:"free daily language practice"},
babbel:{goal:{language:3},format:{structured:2},subject:{lang:3},budget:{low:1,any:1},why:"structured conversation-focused lessons"},
"rosetta-stone":{goal:{language:2},format:{hands:1},subject:{lang:2},budget:{any:1},why:"immersion-style learning across many languages"},
futurelearn:{goal:{career:1,school:1},format:{structured:2},cert:{nice:1,yes:1},subject:{academic:1,business:1},why:"short university courses"},
udacity:{goal:{career:2},subject:{tech:2},cert:{yes:1},budget:{any:2},format:{hands:2},why:"intensive project-based tech programs"}};
const PAID_ONLY=["masterclass","udacity","pluralsight","linkedin-learning","babbel","rosetta-stone","great-courses-plus","futurelearn","domestika","skillshare","datacamp","brilliant","coursera","udemy"];
document.getElementById('quiz').addEventListener('submit',e=>{e.preventDefault();const f=new FormData(e.target);const a={};for(const[k,v]of f)a[k]=v;
const sc=Object.entries(S).map(([k,s])=>{let t=0;for(const q in a){t+=(s[q]&&s[q][a[q]])||0}if(a.budget==='free'&&PAID_ONLY.includes(k))t-=5;return[k,t]}).sort((x,y)=>y[1]-x[1]).filter(x=>x[1]>0).slice(0,3);
const out=document.getElementById('result');out.innerHTML='<h2>Your matches</h2>'+(sc.length?'<ol>'+sc.map(([k])=>`<li><a href="../reviews/${k}.html">${N[k]}</a>: ${S[k].why}.</li>`).join('')+'</ol>':'<p>No strong match. Browse <a href="../reviews/index.html">all reviews</a>.</p>')+'<p>Check current prices in the <a href="../pricing-tracker/index.html">price tracker</a>.</p>';out.focus();});
</script>"""%json.dumps(names)
nos='<noscript><h2>Quick guide without JavaScript</h2><ul><li>Career certificates: <a href="../reviews/coursera.html">Coursera</a>, <a href="../reviews/edx.html">edX</a></li><li>Free: <a href="../reviews/khan-academy.html">Khan Academy</a>, <a href="../reviews/alison.html">Alison</a></li><li>Creative hobbies: <a href="../reviews/skillshare.html">Skillshare</a>, <a href="../reviews/domestika.html">Domestika</a></li><li>Coding: <a href="../reviews/codecademy.html">Codecademy</a>, <a href="../reviews/datacamp.html">DataCamp</a></li><li>Languages: <a href="../reviews/duolingo.html">Duolingo</a>, <a href="../reviews/babbel.html">Babbel</a></li><li>Inspiration: <a href="../reviews/masterclass.html">MasterClass</a></li></ul></noscript>'
body=f"""<h1>Which online course platform fits you?</h1><p>Answer five questions to get one to three matches with reasons. Your answers stay in your browser: nothing is stored or sent.</p>
<h2>What the five questions are doing</h2>
<p>The quiz is a shortlist, not a ranking you can quote. Your answers stay in the browser. The script adds points when a platform's notes match your goal, budget, format, certificate need, and subject, then keeps the top three scores above zero. One rule is blunt: if you choose "free only," platforms we treat as paid only lose five points, which usually drops them off the list. That list, in the script, includes MasterClass, Udacity, Pluralsight, LinkedIn Learning, Babbel, Rosetta Stone, The Great Courses Plus, FutureLearn, Domestika, Skillshare, DataCamp, Brilliant, Coursera, and Udemy. Khan Academy, edX, Alison, Duolingo, and Codecademy are not in that penalty list, which matches the free paths described in their reviews.</p>
<p>Worked example, using those weights. Goal "change or grow my career," budget "I'll pay for the right fit," format "structured courses," certificate "yes," subject "coding, data or IT." Coursera scores 12, Pluralsight scores 7, Udacity scores 7. The reasons on the result line are the short phrases in the script, not a new investigation. A second example: goal "school subjects," budget "free only," format "structured," certificate "no," subject "maths, science or humanities." Khan Academy scores 12, edX scores 7, Alison scores 3. A creative hobby with a low budget and hands on practice surfaces Skillshare, then Domestika, then Codecademy, because hands on practice gives Codecademy points even when the subject is art. Read "who it suits" before you treat a third name as a recommendation.</p>
<h2>What to do with the names</h2>
<p>Open each review. Check the price tracker row. If you might pay for a year, use the calculator. The <a href="../guides/how-to-choose-an-online-course-platform.html">choice guide</a> explains the same fork in longer form. The noscript list further down is the fallback when JavaScript is off. It is a coarser map, not a different opinion.</p>
<h2>Questions readers ask about the result</h2>
<h3>Why did I get a platform I have never heard of?</h3>
<p>The script only knows the platforms in our reviews, and it scores the notes we wrote, not popularity. An unfamiliar third name with a low score is a hint to read one page, not an order to subscribe.</p>
<h3>Can I retake it?</h3>
<p>Yes. Change the answers and submit again. Nothing is saved, so the new result simply replaces the old one on this screen.</p>
<h3>Does a match mean the platform is cheap?</h3>
<p>No. Budget is one input. "I'll pay for the right fit" does not check today's price. The tracker does that.</p><form id="quiz">{qs}<p><button type="submit">Show my matches</button></p></form><div id="result" tabindex="-1" aria-live="polite"></div>{nos}{quizjs}
<p><small>Matches are our editorial judgement based on each platform's features as described in our reviews.</small></p>"""
page("quiz/index.html","Which Online Course Platform Fits You? Quiz","Five quick questions to match you with the online course platform that suits your goal, budget, format and need for a certificate.",body,crumbs=[("Quiz",None)])
