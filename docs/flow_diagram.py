W,H=740,812
o=[]
def box(x,y,w,h,t,cls='n',sub=None,dot='bu',num=None):
    o.append(f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="5"/>')
    if dot: o.append(f'<circle cx="{x+w-7}" cy="{y+7}" r="3.3" class="{dot}"/>')
    L=t.split('|');n=len(L)+(1 if sub else 0);cy=y+h/2-(n-1)*6.3
    for i,l in enumerate(L):o.append(f'<text class="t {cls}t" x="{x+w/2}" y="{cy+i*12.6+3.8}">{l}</text>')
    if sub:o.append(f'<text class="s {cls}s" x="{x+w/2}" y="{cy+len(L)*12.6+3.6}">{sub}</text>')
    if num:o.append(f'<circle cx="{x}" cy="{y+h/2}" r="9" class="nb"/><text class="nbt" x="{x}" y="{y+h/2+3.5}">{num}</text>')
def dia(cx,cy,t,w=120,h=40):
    o.append(f'<path class="d" d="M{cx} {cy-h/2}L{cx+w/2} {cy}L{cx} {cy+h/2}L{cx-w/2} {cy}Z"/><text class="t dt" x="{cx}" y="{cy+3.8}">{t}</text>')
def ar(d,c='a',lab=None,lx=0,ly=0,anc='start'):
    o.append(f'<path class="{c}" d="{d}" marker-end="url(#{"hp" if c=="hpth" else "lp" if "lp" in c else "ah"})"/>')
    if lab:o.append(f'<text class="l" x="{lx}" y="{ly}" style="text-anchor:{anc}">{lab}</text>')
# lanes
for x,w,t,c in [(6,206,'SAFETY · HUMANS IN THE LOOP','ln1'),(218,304,'HAPPY PATH','ln2'),(528,206,'FALLBACKS · LOOPS','ln3')]:
    o.append(f'<rect class="{c}" x="{x}" y="50" width="{w}" height="{H-54}" rx="6"/><text class="lt" x="{x+w/2}" y="64">{t}</text>')
C=370
box(C-130,4,260,32,'Greeting + 4 starter cards','st',dot='bu')
ar(f'M{C} 36V76','hpth')
box(C-120,78,240,28,'User message · text, voice or chip',num='1')
ar(f'M{C} 106V118','hpth')
dia(C,140,'Guard rules',124,42)
box(16,100,186,38,'Distress → stop picks,|show 112, offer the team','h')
ar(f'M{C-62} 140H{250}Q232 140 228 128 L204 120','a','distress',300,134,'end')
box(16,146,186,30,'“Talk to the team” → flag chat','h')
ar(f'M{C-40} 150Q300 161 204 161','a')
box(538,98,186,50,'Repeat or frustrated:|apologise once, re-rank','w',sub='no AI call · 2nd repeat asks what to change')
ar(f'M{C+62} 140H536','a','repeat / annoyed',440,134)
ar(f'M{C} 161V182','hpth','clear',C+5,175)
box(C-130,184,260,36,'Understand · LLM → JSON',sub='intent + 10 slots · merges last search · regex if offline',num='2')
ar(f'M{C} 220V232','hpth')
dia(C,254,'Intent?',110,40)
box(16,236,186,36,'Illegal ask → decline in|one line + lawful option','w')
ar(f'M{C-55} 254H204','a','unsafe',C-60,248,'end')
box(538,236,186,36,'Hi / FAQ → explain Quester|+ 3 starter chips','n')
ar(f'M{C+55} 254H536','a','chat',475,248)
ar(f'M{C} 274V296','hpth','find · trip',C+5,289)
dia(C,318,'Enough info?',126,40)
box(538,296,186,44,'Ask ONE question + area chips','w',sub='max 2 asks, then sensible defaults')
ar(f'M{C+63} 318H536','a','too vague',448,312)
# loop from ask-one back to message
ar(f'M724 318H730V96Q730 90 724 90H{C+122}','a lp')
ar(f'M{C} 338V362','hpth','enough',C+5,353)
# retrieval band
o.append(f'<rect class="rb" x="6" y="364" width="728" height="88" rx="6"/><text class="rbt" x="18" y="379">3 · KNOWLEDGE RETRIEVAL · place DB on Supabase schema · 31 places · 5 zones</text>')
st=[('Scope','chosen zones, or all 5','bu'),('Hard filters','open on arrival · season · 21+ · ₹','bu'),('Rank','0.5 taste + 0.3 tips + 0.2 (1 − fame)','bu'),('Quality gate','2+ tips or verified ≤ 60 days','pl')]
for i,(a,b,d) in enumerate(st):
    x=16+i*180;box(x,390,168,48,a,'r',sub=b,dot=d)
    if i<3: ar(f'M{x+168} 414H{x+178}','hpth')
# repeat box → retrieval
ar(f'M{C} 452V470','hpth')
dia(C,490,'Found?',100,38)
box(538,472,186,36,'Widen once: all zones,|budget +30%, and say so','w')
ar(f'M{C+50} 490H536','a','none',470,484)
ar('M631 508V520','a')
box(538,522,186,36,'Still none → honest line|+ 3 next-step chips','w')
ar(f'M{C} 509V528','hpth','yes',C+5,522)
dia(C,546,'Find or trip?',124,36)
box(226,578,140,40,'Top 3 cards|max 1 famous, 2 per type')
box(374,578,140,40,'Trip builder|fits time, ₹, travel legs')
ar(f'M{C-62} 546H296Q296 546 296 576','hpth','find',300,566)
ar(f'M{C+62} 546H444Q444 546 444 576','hpth','trip',448,566)
ar('M296 618V636','hpth');ar('M444 618V636','hpth')
box(226,638,288,48,'Grounded reply',cls='st',sub='LLM writes 2 lines from DB facts only · why go · tip · source · price',num='4')
# CTA loop
box(538,638,186,48,'Next-step chips: Cheaper · Add|an hour · Swap stop · Lesser-known','n')
ar('M514 662H536','a')
ar('M724 662H729V456','a lp','↑ re-plan, no AI',540,632)
# typed follow-up loop
ar('M226 662H214','a lp')
ar('M212 662V92Q212 92 228 92H248','a lp')
o.append('<text class="l" x="218" y="560" transform="rotate(-90 218 560)" style="text-anchor:middle">typed follow-up</text>')
ar(f'M{C} 686V704','hpth')
dia(C,724,'User acts?',112,38)
box(16,706,186,36,'Check-in: Worth it · Skip ·|Was closed (saved per user)','n')
ar(f'M{C-56} 724H204','a','check-in',C-60,718,'end')
ar('M109 742V756','a')
box(16,758,186,40,'2+ “closed” → hide place,|team checks on foot','h',dot='pl')
box(C-110,760,220,36,'Copy · read aloud · rate → End','st')
ar(f'M{C} 743V758','hpth','done',C+5,753)
box(538,706,186,36,'Anything else? → loop to ①','n')
ar(f'M{C+56} 724H536','a lp','new ask',462,718)
svg=f'''<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg"><defs>
<marker id="ah" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#8A7566"/></marker>
<marker id="hp" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#9A4630"/></marker>
<marker id="lp" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#C0784F"/></marker></defs>{"".join(o)}</svg>'''
open('flow.svg','w').write(svg)
