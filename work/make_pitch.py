import sys, math
from pathlib import Path
sys.path.insert(0, str(Path("work/pdfdeps").resolve()))
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

for name, file in [("UI","segoeui.ttf"),("Bold","segoeuib.ttf"),("Mono","consola.ttf")]:
    pdfmetrics.registerFont(TTFont(name, "C:/Windows/Fonts/"+file))

W,H = 960,540
c = canvas.Canvas("outputs/pitch_deck.pdf", pagesize=(W,H))
c.setTitle("PocketPilot | Prompt-to-Product Pitch")
c.setAuthor("PocketPilot")
INK="#14282C"; DARK="#102328"; DEEP="#0B1B20"; PAPER="#F4F5EF"
WHITE="#FFFFFF"; MINT="#54D9A7"; GREEN="#08734F"; MUT="#526665"
LINE="#D6DFD8"; PALE="#E5F1E8"; GOLD="#B49A65"; SOFT="#A5B7B1"
def color(v): return HexColor(v)
def box(x,y,w,h,fill,stroke=None,r=0,sw=1):
    c.setFillColor(color(fill))
    if stroke: c.setStrokeColor(color(stroke))
    c.setLineWidth(sw)
    if r: c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=int(bool(stroke)))
    else: c.rect(x,H-y-h,w,h,fill=1,stroke=int(bool(stroke)))
def line(x1,y1,x2,y2,col=LINE,sw=1):
    c.setStrokeColor(color(col)); c.setLineWidth(sw); c.line(x1,H-y1,x2,H-y2)
def circ(x,y,r,fill=None,stroke=None,sw=1):
    if fill: c.setFillColor(color(fill))
    if stroke: c.setStrokeColor(color(stroke))
    c.setLineWidth(sw); c.circle(x,H-y,r,fill=int(bool(fill)),stroke=int(bool(stroke)))
def txt(s,x,y,size=16,font="UI",col=INK):
    c.setFillColor(color(col)); c.setFont(font,size); c.drawString(x,H-y-size*.82,s)
def wrap(s,x,y,w,size=17,font="UI",col=INK,leading=None):
    leading=leading or size*1.32
    yy=y
    for para in s.split("\n"):
        row=""
        for word in para.split():
            test=(row+" "+word).strip()
            if row and pdfmetrics.stringWidth(test,font,size)>w:
                txt(row,x,yy,size,font,col); yy+=leading; row=word
            else: row=test
        if row: txt(row,x,yy,size,font,col); yy+=leading
    return yy
def arrow(x,y,col=GREEN):
    line(x,y,x+18,y,col,1.7); line(x+12,y-5,x+18,y,col,1.7); line(x+12,y+5,x+18,y,col,1.7)
def rosette(x,y,r,col=MINT):
    circ(x,y,r,None,col,1)
    circ(x,y,r*.76,None,col,1)
    for i in range(16):
        a=i*math.tau/16
        line(x+math.cos(a)*r*.30,y+math.sin(a)*r*.30,
             x+math.cos(a+.09)*r*.72,y+math.sin(a+.09)*r*.72,col,1)
    circ(x,y,r*.23,None,col,1.5)
def header(n,section,title,sub=None):
    box(0,0,W,H,PAPER)
    box(55,33,22,4,GREEN)
    txt(section.upper(),86,27,11,"Mono",GREEN)
    txt(title,55,63,37,"Bold",INK)
    if sub: wrap(sub,57,113,840,17,"UI",MUT)
    line(55,500,905,500)
    txt("POCKETPILOT  /  PROMPT-TO-PRODUCT",55,514,9,"Mono",MUT)
    txt(f"{n:02d} / 09",850,512,12,"Mono",GREEN)
def finish(): c.showPage()
def label(s,x,y,col=GREEN): txt(s.upper(),x,y,11,"Mono",col)
def icon(kind,x,y,col=GREEN):
    # Icons occupy a 40 x 40 area.
    if kind=="receipt":
        box(x+8,y+3,24,33,PAPER,col,3,1.6)
        for j in range(3): line(x+13,y+11+j*6,x+27,y+11+j*6,col,1.4)
    elif kind=="bars":
        line(x+3,y+35,x+37,y+35,col,1.5)
        for j,h in enumerate((13,25,19)): box(x+7+j*10,y+34-h,6,h,col,None,2)
    elif kind=="target":
        for r in (16,10,4): circ(x+20,y+20,r,None,col,1.5)
    elif kind=="swipe":
        box(x+8,y+7,24,26,PAPER,col,4,1.6)
        line(x+1,y+20,x+7,y+20,col,1.6); line(x+1,y+20,x+4,y+17,col,1.6)
        line(x+33,y+20,x+39,y+20,col,1.6); line(x+36,y+17,x+39,y+20,col,1.6)
    elif kind=="spark":
        for a,b in [((20,3),(24,15)),((24,15),(37,20)),((37,20),(24,25)),
                    ((24,25),(20,37)),((20,37),(15,25)),((15,25),(3,20)),
                    ((3,20),(15,15)),((15,15),(20,3))]:
            line(x+a[0],y+a[1],x+b[0],y+b[1],col,1.5)
    else:
        circ(x+20,y+20,15,None,col,1.5); line(x+12,y+20,x+18,y+26,col,1.5); line(x+18,y+26,x+29,y+13,col,1.5)
def card(x,y,w,h,kicker,title,body,kind):
    box(x,y,w,h,WHITE,LINE,13)
    box(x+17,y+17,45,45,PALE,None,10)
    icon(kind,x+20,y+20)
    label(kicker,x+18,y+78)
    txt(title,x+18,y+101,21,"Bold")
    wrap(body,x+18,y+134,w-36,16,"UI",MUT)
def real_screen(name,x,y,h):
    # Original portrait captures from the running mobile web demo.
    w=h*375/811
    box(x-3,y-3,w+6,h+6,INK,None,8)
    c.drawImage("work/mobile_capture/"+name+".jpg",x,H-y-h,w,h)
    label("REAL SCREENSHOT / "+name,x,y+h+10)
    return w

# 01 Cover
box(0,0,W,H,DARK)
for x in range(552,960,24): line(x,0,x,H,"#1A3438",.5)
for y in range(0,540,24): line(530,y,960,y,"#1A3438",.5)
box(55,47,30,5,MINT)
txt("ATLAS HACKATHON 2026",55,66,13,"Mono",SOFT)
txt("PocketPilot",52,151,61,"Bold",WHITE)
wrap("A student budget coach for everyday UPI spending.",57,232,460,25,"UI",WHITE,32)
box(57,343,340,34,"#214039",None,17)
txt("Built Prompt-to-Product with ChatGPT",70,352,14,"Bold",MINT)
txt("STUDENT BUDGET STUDIO",57,481,11,"Mono",SOFT)
# Illustrative product card, not a screenshot.
box(555,91,344,347,DEEP,"#2D4A4A",19)
box(573,110,308,103,"#21433D",None,12)
label("AVAILABLE TO SPEND",588,126,MINT)
txt("Weekly allowance",588,151,21,"Bold",WHITE)
rosette(843,162,27,MINT)
box(573,225,308,193,"#173136",None,12)
txt("Spending view",589,241,17,"Bold",WHITE)
for y in (287,315,343,371): line(591,y,858,y,"#29454A",.7)
for i,h in enumerate((35,64,47,84,58,40,72)):
    box(597+i*37,383-h,20,h,MINT if i==3 else "#397B66",None,4)
txt("INTERFACE ILLUSTRATION",574,454,10,"Mono",SOFT)
txt("01 / 09",848,497,12,"Mono",MINT)
finish()

# 02 Problem
header(2,"The problem","Small payments add up.","Students need a clear view of everyday spending and savings goals.")
card(55,163,264,228,"01 / INPUT","Many small payments","Canteen food, rides and shopping are easy to lose track of.","receipt")
card(348,163,264,228,"02 / PATTERN","Scattered context","Manual logging takes effort. Individual alerts show no weekly pattern.","bars")
card(641,163,264,228,"03 / GOAL","Less clarity","Without a spending picture, it is harder to plan around a savings goal.","target")
box(55,420,850,52,PALE,None,10)
txt("The gap",70,436,17,"Bold",GREEN)
txt("Turn individual payments into a weekly picture students can act on.",158,437,16,"UI",INK)
finish()

# 03 Solution
header(3,"The solution","One place to review and plan.")
wrap("PocketPilot brings expense review, a savings goal and spending insights together.",57,115,600,17,"UI",MUT)
for i,(title,body,kind) in enumerate([
    ("Capture","Enter an expense or review a payment in the inbox.","receipt"),
    ("Sort","Swipe a card into a category or tap the category button.","swipe"),
    ("Understand","See weekly spending, a monthly recap and coaching.","bars")]):
    y=174+i*91
    box(55,y,590,78,WHITE,LINE,12)
    box(69,y+16,45,45,PALE,None,9)
    icon(kind,71,y+18)
    label("STEP "+str(i+1),129,y+12)
    txt(title,129,y+33,20,"Bold")
    wrap(body,259,y+27,366,16,"UI",MUT,21)
txt("Mobile web demo - sample data",57,465,15,"UI",MUT)
real_screen("home",711,75,395)
finish()

# 04 Demo
header(4,"Key features & demo flow","Three screens to show.")
wrap("Walk through the web demo's sample flow.",57,115,405,17,"UI",MUT)
for i,(title,body) in enumerate([
    ("Set up","Enter a name, goal and budget. Choose a theme."),
    ("Sort a payment","Simulate UPI. Swipe left, right or up; tap for Other."),
    ("Review spending","Open Recap for trends and categories. Coach shows weekly patterns.")]):
    y=165+i*86
    label("0"+str(i+1),57,y)
    txt(title,92,y-3,20,"Bold")
    wrap(body,92,y+24,355,16,"UI",MUT,21)
box(55,432,409,42,PALE,None,9)
txt("AI summaries require your own API key.",70,445,15,"UI",GREEN)
real_screen("inbox",505,80,383)
real_screen("recap",718,80,383)
finish()

# 05 Journey
header(5,"Prompt-to-product journey","The build was steered in stages.","ChatGPT helped turn successive product decisions into working iterations.")
stages=[
    ("01","Initial vision","Student budget helper with AI, goals and UPI expense review."),
    ("02","Design pivots","Smooth swipes, personal setup and Tamil Nadu artwork."),
    ("03","Refinements","Dropped the 90-minute constraint. Extended charts, controls and Kerala art."),
    ("04","Shipped build","Web demo plus Android debug APK. Device capture remains untested.")]
line(75,196,870,196,GREEN,2)
for i,(num,title,body) in enumerate(stages):
    x=55+i*215
    circ(x+15,196,8,MINT,GREEN,1.4)
    label(num,x,220)
    txt(title,x,240,18,"Bold")
    wrap(body,x,270,195,15,"UI",MUT,20)
box(55,382,850,89,INK,None,11)
label("PROMPT RECEIPTS",72,395,MINT)
txt('"forget the 90min mark"',72,420,16,"Mono",WHITE)
txt('"there should tamil touch in charts and financial controls too"',330,420,13,"Mono",WHITE)
finish()

# 06 Architecture
header(6,"How it works","From payment to insight.","The same review flow works with simulated web payments or Android notification candidates.")
nodes=[("INPUT","Payment input","Android alert or web simulation"),
       ("PROCESS","Parse + review","Android parses alerts; user checks details"),
       ("STORE","Local ledger","JavaScript saves categorized expenses locally"),
       ("OUTPUT","Insights","Weekly views, monthly charts and coaching")]
for i,(tag,title,body) in enumerate(nodes):
    x=55+i*216
    box(x,181,196,165,WHITE,LINE,11)
    label(tag,x+14,196)
    txt(title,x+14,221,19,"Bold")
    wrap(body,x+14,251,165,15,"UI",MUT,20)
    if i<3: arrow(x+198,263)
line(792,347,792,373,GREEN,1.5)
line(792,373,504,373,GREEN,1.5)
line(504,373,504,386,GREEN,1.5)
box(425,386,480,80,INK,None,10)
label("OPTIONAL AI",442,398,MINT)
wrap("User requests recap or coaching; aggregate figures go to OpenAI.",442,419,440,16,"UI",WHITE,20)
finish()

# 07 Stack
header(7,"Tech stack & AI workflow","Two uses of AI, clearly separated.","ChatGPT supported the build. OpenAI is optional inside the product.")
box(55,161,411,265,WHITE,LINE,13)
label("PRODUCT STACK",74,180)
for j,(a,b) in enumerate([
    ("Interface","HTML, CSS, JavaScript and SVG"),
    ("Android","Java and WebView"),
    ("Web demo","Python local server"),
    ("Storage","Browser/WebView local storage")]):
    yy=206+j*48
    txt(a,74,yy,16,"Bold")
    txt(b,174,yy,15,"UI",MUT)
    if j<3: line(74,yy+31,446,yy+31)
box(488,161,417,265,INK,None,13)
label("AI WORKFLOW",507,180,MINT)
wrap("ChatGPT helped scope, generate code, refine UI and copy, and debug the build.",507,210,371,18,"UI",WHITE,24)
wrap("Optional runtime calls use the OpenAI Responses API. Default model field is gpt-4.1-mini.",507,291,371,17,"UI",SOFT,23)
box(55,443,850,30,PALE,None,7)
txt("Trade-off  /  Local charts work without a paid API; generated coaching is opt-in.",70,451,15,"UI",GREEN)
finish()

# 08 Limits
header(8,"Use cases & limits","Useful as a prototype.","For students who want to review everyday spending against a weekly plan.")
box(55,163,408,278,WHITE,LINE,13)
label("PRACTICAL ADOPTION",74,181)
txt("Try the sample flow",74,207,22,"Bold")
wrap("Set a goal, simulate a payment, categorize it and inspect the recap. Add your own API key only if you want generated coaching.",74,242,355,17,"UI",MUT,23)
box(485,163,420,278,INK,None,13)
label("CURRENT LIMITS",505,181,MINT)
wrap("Web payments are simulated. Android notification parsing needs real-device testing and can miss differently worded alerts.",505,208,374,17,"UI",WHITE,23)
wrap("Play Protect reportedly resisted the debug APK install. AI calls can incur charges.",505,295,374,17,"UI",SOFT,23)
txt("No production rollout claimed.",505,392,15,"Mono",MINT)
finish()

# 09 Roadmap
header(9,"Roadmap & call to action","Next: validate on devices.","Move from a working prototype toward a distributable student app.")
for i,(title,body,kind) in enumerate([
    ("Test capture","Check real payment alerts across supported apps and devices.","receipt"),
    ("Harden review","Refine parsing, duplicate handling and correction flows.","check"),
    ("Prepare release","Test distribution through Google Play and collect student feedback.","target")]):
    card(55+i*293,161,264,229,"MILESTONE 0"+str(i+1),title,body,kind)
box(55,417,850,56,INK,None,10)
txt("Try the demo",73,435,19,"Bold",MINT)
txt("Review a payment, sort it, then open the monthly recap.",215,436,17,"UI",WHITE)
finish()
c.save()
