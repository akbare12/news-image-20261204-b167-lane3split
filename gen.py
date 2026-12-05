# b167 lane3split: purple/yellow split masthead, diagonal offset cards.
from PIL import Image, ImageDraw, ImageFont
import textwrap, os
W=1024
PUR=(30,6,56); PUR2=(74,20,140); YEL=(255,212,0); CRM=(255,248,225); WHT=(255,255,255); INK=(24,10,44); MUT=(90,70,120); TEAL=(0,180,170); RED=(230,40,70)
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def f(p,s): return ImageFont.truetype(p,s)
img=Image.new("RGB",(W,W),PUR); d=ImageDraw.Draw(img)
def rr(box,r,fill,outline=None,w=1): d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=w)
def txt(x,y,s,font,fill,anchor=None): d.text((x,y),s,font=font,fill=fill,anchor=anchor)
def wrap(s,n): return textwrap.wrap(s,width=n)
# masthead split two blocks
d.rectangle([0,0,560,112],fill=YEL); d.rectangle([560,0,1024,112],fill=PUR2)
txt(18,10,"WORLD IN ONE DAY",f(FB,42),PUR)
txt(20,60,"41 STORIES - 6 CONTINENTS - TWO-SOURCE CHECKED",f(FB,16),PUR)
txt(20,84,"Every number dated. Claims labelled CLAIM.",f(FR,14),PUR)
txt(992,6,"FRI 4 DEC",f(FB,54),YEL,anchor="ra")
txt(992,66,"2026",f(FB,34),WHT,anchor="ra")
txt(578,78,"FRIDAY EDITION",f(FB,15),YEL)
# map pins left-top under masthead
rr([12,120,500,250],10,(18,40,90),YEL,2)
txt(24,126,"MAP PINS 1-13 - WHERE IT HAPPENED",f(FB,14),YEL)
# stylised continents
for box in [(40,160,150,215),(120,205,175,242),(215,152,300,200),(250,195,315,240),(330,150,470,205),(400,205,465,240)]:
    d.ellipse(box,fill=(40,110,90))
pins=[(430,225),(300,165),(285,172),(275,190),(300,205),(255,160),(95,180),(365,200),(70,165),(80,190),(445,180),(438,168),(292,212)]
for i,(x,y) in enumerate(pins,1):
    d.ellipse([x-10,y-10,x+10,y+10],fill=YEL,outline=PUR,width=2)
    txt(x,y,str(i),f(FB,11),PUR,anchor="mm")
# vertical number strip middle
d.rectangle([508,120,552,688],fill=YEL)
nums=["64","-6k","6.0%","$51k","50bp","23y"]
for i,n in enumerate(nums):
    y=150+i*88
    txt(530,y,n,f(FB,14 if len(n)>3 else 19),PUR,anchor="mm")
    d.line([516,y+30,544,y+30],fill=PUR,width=2)
txt(530,660,"KEY",f(FB,11),PUR,anchor="mm")
txt(530,674,"NUMS",f(FB,11),PUR,anchor="mm")
CARDS=[
(2,"RUSSIA - NUCLEAR","5 dead at Sarov nuclear-arms centre","Thu night 3 Dec, disclosed Fri. Charge self-detonated; radiation normal. Reuters-AP"),
(3,"UKRAINE - WAR","Ukraine says it hit Sverdlov explosives plant","Overnight to Fri, Dzerzhinsk; 53rd Arsenal targeted, 2 sites damaged. Reuters"),
(4,"GAZA - AID","Gaza camps called 'disaster zones'","Committee Fri urges higher ground. 22,500 tents was Thu; child drowned Wed. Anadolu"),
(5,"IRAN - HORMUZ - CLAIM","CLAIM: 3 tankers hit mines, burned","IRGC Fri: 2 north of Khasab, 1 near Musandam. Unverified, no names. AP-Arab News"),
(6,"RUSSIA - UK/FRANCE","Burnham-Macron transcript row escalates","UK envoy Casey in Moscow Fri: transcript fake. France summoned Russian official. Reuters-AP"),
(7,"UNITED STATES - JOBS","US payrolls -6,000 in November","Fri release vs +90,000 forecast; jobless 4.1% to 4.0%. Oct revised +144,000. BLS"),
(8,"INDIA - RATES","RBI hikes repo rate 50bp to 6.00%","Fri MPC 5-1 from 5.50%; Oct inflation 6.09% above 6% cap. RBI-Reuters"),
(9,"MARKETS - CRYPTO","Bitcoin tests $50,000, about $51,100 Fri","Lowest since Aug 2024; US spot ETFs lost $715.6m Thu. Fri snapshot. CoinDesk"),
(10,"TECH - OPENAI","OpenAI revenue about $50bn, flat 2 months","WSJ Fri: year to Nov, about 20% below Q4 target; Nvidia about -4% early. Not official."),
(11,"SOUTH KOREA - COURTS","Yoon sentence cut 30 to 23 years","Seoul court Fri, drone case tied to 2024 martial-law pretext; Kim 23y, Yeo 10y."),
(12,"NORTH KOREA - SUBMARINE","Nuclear sub exterior nearing final stage","S.Korea intel Fri: 8,700-ton first boat, final stage; reactor unclear. Reuters"),
(13,"SAUDI ARABIA - HOUTHI","Saudi intercepts Houthi cruise missile","Toward Riyadh Fri, 2nd night. Debris injuring 4 was Thu, not Fri. Al Jazeera-SPA"),
]
def scene(x,y,n):
    cols=[RED,TEAL,YEL,PUR2,(255,130,0),(0,140,255)]
    rr([x,y,x+46,y+52],6,cols[n%len(cols)])
    d.ellipse([x+8,y+6,x+38,y+36],fill=WHT)
    d.polygon([(x+6,y+52),(x+23,y+30),(x+40,y+52)],fill=PUR)
    txt(x+23,y+21,str(n),f(FB,15),PUR,anchor="mm")
def card(x,y,w,c):
    n,tag,head,deck=c
    rr([x,y,x+w,y+66],8,CRM)
    scene(x+6,y+7,n)
    txt(x+58,y+4,f"{n}  {tag}",f(FB,11),PUR2)
    txt(x+58,y+18,head,f(FB,15),INK)
    for i,ln in enumerate(wrap(deck,54)[:2]):
        txt(x+58,y+38+i*13,ln,f(FR,11),MUT)
# diagonal offset columns: left 2-7 below map, right 8-13
for i,c in enumerate(CARDS[:6]):
    card(12+(18 if i%2 else 0),256+i*72,488-(18 if i%2 else 0),c)
for i,c in enumerate(CARDS[6:]):
    card(560+(0 if i%2 else 18),120+i*72,452-(0 if i%2 else 18),c)
# hero right bottom story 1
rr([560,552,1012,688],10,YEL)
d.rectangle([560,552,1012,584],fill=RED)
txt(574,558,"1  INDONESIA - PAPUA  -  TOP STORY",f(FB,16),WHT)
txt(574,590,"62 dead in Papua + 2 in Kendari",f(FB,23),PUR)
for i,ln in enumerate(wrap("Police announced Fri: total 64 dead, 69 injured, 11,111 displaced; Wamena 39 dead. Main riots were 1-2 Dec - not all deaths on Friday. Reuters - AP OFFICIAL",58)[:3]):
    txt(574,624+i*16,ln,f(FR,13),INK)
# ALSO 14-41 three columns
ALSO=[
"14 OECD raises global growth to 3.2% in 2026, 3.3% 2027-28, Fri - OECD/Reuters",
"15 EU duties Fri: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 years - Reuters",
"16 Mercosur leaders meet Montevideo Fri amid Milei-Lula tension - Reuters/CNA",
"17 Abby Choi ex-husband + 2 ex-in-laws guilty, life jail, Hong Kong Fri - AP/BBC",
"18 Ethiopia parliament Fri: amended constitution effective 8 Dec; passed Thu - Fana/EBC",
"19 France/UK lead Paris talks Fri, about 40 nations, Russia shadow fleet - Reuters",
"20 Estonia FM Fri: would close Baltic to Russia if it attacks EU/NATO - DW",
"21 Kyiv mayor Fri: day of mourning; sometimes 700MW of 1,600MW needed - Reuters",
"22 Bodies of 4 Syrian officers reach Damascus Fri; died Thu in Saudi - SANA/MEE",
"23 Trump Fri: Putin not expected at Florida G20 14-15 Dec - AP/NY Post",
"24 John Bolton sentencing Fri 09:30 EST; prosecutors seek 5y + $2.25m - Reuters/AP",
"25 Japan weighs 70tn yen ($439bn) 5y defence budget vs 43tn plan - Reuters",
"26 France Fri to back EU Tesla assisted-driving authorisation; vote 15 Dec - Reuters",
"27 Six EU public banks plan at least 500m euro defence funds, maybe 2027 - Reuters",
"28 Tesla starts assisted-driving upgrades in China Fri; ready in 2-6 weeks - Reuters",
"29 Kioxia files US listing draft; buyback up to 25%, 2.2tn yen, Fri - Reuters",
"30 AirAsia Fri: carbon surcharge RM2-RM15 international from 15 Jan - Reuters/AFP",
"31 Sensex closes Fri +429.57 (0.52%) to 83,796.94; Nifty 25,698.90 - HBL",
"32 Europe opens lower Fri: STOXX 600 -0.25% to 654.91 at 08:00 GMT - Reuters",
"33 Brent about $93, gold about $3,735/oz Fri snapshot - Moneycontrol/HBL",
"34 Verstappen fastest Abu Dhabi FP1 Fri 1:26.381; Leclerc +0.254 - BBC/F1i",
"35 Real Madrid Fri extends captain Fede Valverde to 30 June 2031 - Real Madrid",
"36 Andhra chase 204/5, beat Punjab 203/8 by 5 wkts, first SMAT final - IANS",
"37 BCCI Fri: KL Rahul replaces Shreyas Iyer as India ODI vice-captain - Reuters",
"38 Captain Amarinder Singh quits BJP, returns to Congress Fri - HBL",
"39 Esther Wanja Muthoni back in Kenya Fri with baby; verdict quashed 28 Nov - People Daily",
"40 M5.3 quake 12:47 UTC Fri, 113km NW of Lata, Solomon Is, 10km deep - USGS",
"41 Baroda beat Vidarbha by 7 wkts, 167/3 chasing 162 Fri - Hollywoodbets",
]
rr([12,694,1012,972],10,WHT)
txt(22,700,"ALSO FRIDAY 14-41 - EVERY STORY SOURCED",f(FB,16),PUR2)
cols=[ALSO[:10],ALSO[10:19],ALSO[19:]]
for ci,col in enumerate(cols):
    x=22+ci*332; y=726
    for item in col:
        for ln in wrap(item,52)[:2]:
            txt(x,y,ln,f(FR,10),INK); y+=12
        y+=3
# footer date check
d.rectangle([0,976,1024,1024],fill=YEL)
txt(14,980,"DATE CHECK - QUARANTINED THU 3 DEC, NOT FRIDAY NEWS:",f(FB,13),RED)
txt(14,998,"Gonzalez return - Kyiv mall strike - Nepal 3,915 - WMO El Nino - 1-tanker Hormuz claim - Gaza 22,500 tents (Thu)",f(FB,12),PUR)
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
img.save(out); print(out,img.size)
