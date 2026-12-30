#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math, wave, struct

ROOT=Path(".")
M=ROOT/"assets/menus"; A=ROOT/"assets/audio"; X=ROOT/"authoring"
for p in (M,A,X): p.mkdir(parents=True,exist_ok=True)
W,H=720,576
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(sz,b=False):
    try:return ImageFont.truetype(BOLD if b else FONT,sz)
    except:return ImageFont.load_default()

pages=[
("language","NOVA  /  MEDIA SYSTEM",["ENGLISH","SRPSKI"],[2,3]),
("home_en","Good evening. Your entertainment hub is ready.",["GAMES","THEMES","SETTINGS","LANGUAGE","ABOUT NOVA","MEDIA"],[4,6,8,1,10,12]),
("home_sr","Dobro vece. Tvoj centar zabave je spreman.",["IGRE","TEME","PODEŠAVANJA","JEZIK","O NOVA SISTEMU","MEDIJI"],[5,7,9,1,11,13]),
("games_en","Choose a game",["SIGNAL HUNT","MEMORY GRID (PLANNED)","HOME"],[14,16,2]),
("games_sr","Izaberi igru",["LOV NA SIGNAL","MEMORIJA (U PLANU)","POČETNA"],[15,17,3]),
("themes_en","Choose your home-screen theme",["DARK","LIGHT","NEON","HOME"],[2,18,20,2]),
("themes_sr","Izaberi temu početnog ekrana",["TAMNA","SVETLA","NEON","POČETNA"],[3,19,21,3]),
("settings_en","Settings",["LANGUAGE","THEMES","REMOTE GUIDE","HOME"],[1,6,26,2]),
("settings_sr","Podešavanja",["JEZIK","TEME","UPUTSTVO ZA DALJINSKI","POČETNA"],[1,7,27,3]),
("about_en","NOVA Media System  /  DVD Edition",["PAL DVD • 16:9 • REMOTE CONTROL","Designed for classic DVD players","HOME"],[10,10,2]),
("about_sr","NOVA Media System  /  DVD Edition",["PAL DVD • 16:9 • DALJINSKI","Dizajnirano za klasične DVD plejere","POČETNA"],[11,11,3]),
("media_en","Media library",["VIDEO LIBRARY COMING LATER","No videos in this first build","HOME"],[12,12,2]),
("media_sr","Medijska biblioteka",["VIDEO BIBLIOTEKA STIŽE KASNIJE","U ovom izdanju nema videa","POČETNA"],[13,13,3]),
("puzzle_en","SIGNAL HUNT  /  Find the correct signal",["SIGNAL A","SIGNAL B","SIGNAL C","GAME CENTER"],[22,23,23,4]),
("puzzle_sr","LOV NA SIGNAL  /  Pronađi pravi signal",["SIGNAL A","SIGNAL B","SIGNAL C","CENTAR IGARA"],[23,22,23,5]),
("memory_en","Memory Grid",["PLANNED FOR A FUTURE BUILD","GAME CENTER","HOME"],[16,4,2]),
("memory_sr","Memorija",["PLANIRANO ZA BUDUĆE IZDANJE","CENTAR IGARA","POČETNA"],[17,5,3]),
("home_light_en","NOVA  /  LIGHT THEME",["GAMES","THEMES","SETTINGS","LANGUAGE","ABOUT NOVA","MEDIA"],[4,6,8,1,10,12]),
("home_light_sr","NOVA  /  SVETLA TEMA",["IGRE","TEME","PODEŠAVANJA","JEZIK","O NOVA SISTEMU","MEDIJI"],[5,7,9,1,11,13]),
("home_neon_en","NOVA  /  NEON THEME",["GAMES","THEMES","SETTINGS","LANGUAGE","ABOUT NOVA","MEDIA"],[4,6,8,1,10,12]),
("home_neon_sr","NOVA  /  NEON TEMA",["IGRE","TEME","PODEŠAVANJA","JEZIK","O NOVA SISTEMU","MEDIJI"],[5,7,9,1,11,13]),
("win_en","SIGNAL FOUND  /  WELL DONE",["PLAY AGAIN","GAME CENTER","HOME"],[14,4,2]),
("win_sr","SIGNAL PRONAĐEN  /  BRAVO",["IGRAJ PONOVO","CENTAR IGARA","POČETNA"],[14,5,3]),
("lose_en","SIGNAL NOT FOUND  /  TRY AGAIN",["TRY AGAIN","GAME CENTER","HOME"],[14,4,2]),
("lose_sr","SIGNAL NIJE PRONAĐEN  /  POKUŠAJ PONOVO",["POKUŠAJ PONOVO","CENTAR IGARA","POČETNA"],[15,5,3]),
("remote_en","Remote control",["ARROWS  •  MOVE","OK  •  SELECT","MENU  •  HOME","BACK  •  PREVIOUS"],[26,26,2,2]),
("remote_sr","Daljinski upravljač",["STRELICE  •  KRETANJE","OK  •  IZBOR","MENU  •  POČETNA","BACK  •  NAZAD"],[27,27,3,3]),
]
# create a calm, quiet 12-second ambient loop
rate=48000; duration=12
with wave.open(str(A/"nova_ambient.wav"),"wb") as wf:
    wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(rate)
    frames=[]
    for i in range(rate*duration):
        t=i/rate
        v=int(500*(math.sin(2*math.pi*110*t)+0.45*math.sin(2*math.pi*164.81*t))*0.5)
        frames.append(struct.pack("<hh",v,v))
    wf.writeframes(b"".join(frames))

for idx,(key,title,labels,dests) in enumerate(pages,1):
    base=Image.new("RGB",(W,H),(8,17,35)); pix=base.load()
    for y in range(H):
        for x in range(W):
            q=y/H
            pix[x,y]=(int(8+7*q),int(17+13*q),int(35+24*q))
    d=ImageDraw.Draw(base)
    d.rounded_rectangle((28,24,692,552),radius=22,outline=(36,72,111),width=2)
    d.text((54,42),"NOVA",font=font(25,True),fill=(105,190,255))
    d.text((154,51),"MEDIA SYSTEM  /  DVD EDITION",font=font(12,True),fill=(130,157,190))
    d.text((54,112),title[:48],font=font(24,True),fill=(244,248,255))
    # selectable rows/cards
    n=len(labels); cols=2 if n>=4 else 1
    rows=math.ceil(n/cols); cw=286 if cols==2 else 580
    ch=70 if cols==2 else 62
    # The unselected appearance is baked into the MPEG background.
    # Keep both DVD button-state masks binary and geometrically identical.
    highlight=Image.new("P",(W,H),0)
    select=Image.new("P",(W,H),0)
    highlight.putpalette([0,0,0,90,175,255]+[0,0,0]*254)
    select.putpalette([0,0,0,255,205,90]+[0,0,0]*254)
    hd=ImageDraw.Draw(highlight); sd=ImageDraw.Draw(select)
    for j,label in enumerate(labels):
        col=j//rows if cols==2 else 0; row=j%rows
        x=54+col*(cw+18); y=190+row*(ch+13)
        d.rounded_rectangle((x,y,x+cw,y+ch),radius=12,fill=(17,37,65),outline=(48,89,132),width=2)
        d.text((x+18,y+22),label[:34],font=font(16,True),fill=(221,237,255))
        hd.rounded_rectangle((x,y,x+cw,y+ch),radius=12,outline=1,width=4)
        sd.rounded_rectangle((x,y,x+cw,y+ch),radius=12,outline=1,width=4)
    d.text((54,515),"ARROWS  Navigate     OK  Select     MENU  Home",font=font(13),fill=(128,158,193))
    base.quantize(colors=8, method=Image.Quantize.MEDIANCUT).save(M/f"{key}.png")
    highlight.save(M/f"{key}_highlight.png",transparency=0,optimize=True)
    select.save(M/f"{key}_select.png",transparency=0,optimize=True)
    # Normal appearance comes from the menu MPEG; SPU carries only states.
    buttons=[]
    for j,label in enumerate(labels):
        col=j//rows if cols==2 else 0; row=j%rows
        x=54+col*(cw+18); y=190+row*(ch+13)
        buttons.append(f'<button x0="{x}" y0="{y}" x1="{x+cw}" y1="{y+ch}" />')
    xml=f'''<subpictures><stream><spu start="00:00:00.00" highlight="assets/menus/{key}_highlight.png" select="assets/menus/{key}_select.png" force="yes">{''.join(buttons)}</spu></stream></subpictures>'''
    (X/f"{key}_spumux.xml").write_text(xml)
# menu map for authoring XML; each PGC has explicit remote-button commands
pgcs=[]
for i,(key,title,labels,dests) in enumerate(pages,1):
    btns="".join(f"<button>jump menu {dest};</button>" for dest in dests)
    pgcs.append(f'<pgc><vob file="build/menus/{key}.mpg" pause="inf"/>{btns}<post>jump menu {i};</post></pgc>')
(X/"dvdauthor.xml").write_text('<dvdauthor dest="build/DVD"><vmgm><fpc>jump menu 1;</fpc><menus><video format="pal" aspect="16:9"/>'+''.join(pgcs)+'</menus></vmgm><titleset><titles><video format="pal" aspect="16:9"/><pgc><vob file="build/raw/home_en.mpg"/></pgc></titles></titleset></dvdauthor>')
print(f"Generated {len(pages)} NOVA menu screens.")
