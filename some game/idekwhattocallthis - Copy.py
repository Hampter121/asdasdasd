import pygame
import sys
import random
import os
import json
import math
from collections import deque

pygame.init()

if not os.path.exists("worlds"):
    os.makedirs("worlds")

yuriA,yuriB=900,500
yuriC=40
yuriD=0.6
yuriE=-12
yuriF=5
yuriG=120
yuriEK=False

yuriH=pygame.display.set_mode((yuriA,yuriB))
yuriI=pygame.time.Clock()
yuriJ=pygame.font.SysFont(None,24)

yuriK=(135,206,235)
yuriL=(60,180,75)
yuriM=(120,80,40)
yuriN=(120,120,120)
yuriO=(0,120,255)
yuriP=(0,200,0)
yuriQ=(255,255,0)
yuriDY=(139,90,43)
yuriDZ=(34,139,34)
yuriEA=(40,40,40)
yuriEN=(50,50,50)
yuriEO=(255,0,0)
yuriET=(30,30,30)
yuriEU=(180,180,180)
yuriEV=(20,20,20)
yuriEW=(120,120,120)
yuriFH=(0,255,255)
yuriFO=(101,67,33)
yuriFP=(40,40,40)
yuriFQ=(160,160,160)
yuriFR=(100,255,255)
yuriFS=(100,100,100)
yuriFW=(180,0,255)
yuriFX=(255,255,0)
yuriDIM_COLLAPSE=False
yuriDIM_COLLAPSE_TIMER=0
yuriDIM_COLLAPSE_PHASE=0
yuriPEEK=False
yuriPEEK_TIMER=0

yuriR={}
yuriS=set()
yuriT=set()
yuriU=16

yuriV=None
yuriW="haminator"
yuriX=""
yuriFK=False

yuriY=[200,100]
yuriZ=pygame.Rect(*yuriY,30,40)
yuriAA=0
yuriAB=False

yuriAC=1
yuriAD=0
yuriAE=10
yuriAF=yuriAE

yuriEP=False
yuriEQ=[[None]*3 for _ in range(3)]
yuriER=[]
yuriEX=False
yuriEY=0
yuriFI=False
yuriFJ=0
yuriFM=0
yuriFN={0:["grass","dirt","leaves","wood","torch"],1:["stone"],2:["coal"],3:["iron"],4:["diamond"],5:["grass","dirt","leaves","wood","stone","coal","iron","diamond","time_prism","torch"],6:["grass","dirt","leaves","wood","stone","coal","iron","diamond","time_prism","torch"]}
yuriEZ=False
yuriFA=""
yuriFB=[]
yuriFC=5000
yuriFD=False
yuriFE=[[None for _ in range(9)] for _ in range(4)]
yuriFF=None
yuriFG=None
yuriFT=False
yuriFU=None
yuriFV=[]
yuriDIM_BLOCKS={}
yuriDIM_GEN=set()
yuriDIM_PLAYER_X=500
yuriDIM_PLAYER_Y=0
yuriDIM_HOTBAR=["sword"]+[None]*8
yuriDIM_AK=None
yuriDIM_PARTICLES=[]
yuriDIM_FLASH_TIME=0
yuriDIM_FLASH_COLOR=(15,0,30)
yuriDIM_BG_COLOR=(15,0,30)

def yuriAG(x):return 10+x*5

def yuriES():
    pattern=[[yuriEQ[r][c] for c in range(3)] for r in range(3)]
    if(pattern[0][0]=="dirt" and pattern[0][2]=="dirt" and pattern[1][1]=="dirt" and
       pattern[2][0]=="dirt" and pattern[2][2]=="dirt" and
       pattern[0][1]=="stone" and pattern[1][0]=="stone" and pattern[1][2]=="stone" and pattern[2][1]=="stone"):
        return "tnt"
    if all(pattern[r][c]=="coal" for r in range(3) for c in range(3)):
        return "coal_block"
    if all(pattern[r][c]=="iron" for r in range(3) for c in range(3)):
        return "iron_block"
    if(pattern[0][0]=="iron" and pattern[0][1]=="iron" and pattern[0][2]=="iron" and
       pattern[1][0]=="iron" and pattern[1][2]=="iron" and pattern[2][0]=="iron" and pattern[2][2]=="iron" and
       pattern[1][1] is None and pattern[2][1] is None):
        return "iron_gear"
    if(pattern[0][0]=="iron" and pattern[0][1]=="iron" and pattern[0][2]=="iron" and
       pattern[1][0]=="iron" and pattern[1][2]=="iron" and
       pattern[1][1] is None and pattern[2][0] is None and pattern[2][1] is None and pattern[2][2] is None):
        return "helmet"
    if(pattern[0][0]=="diamond" and pattern[0][1]=="diamond" and pattern[0][2]=="diamond" and
       pattern[1][0]=="diamond" and pattern[1][2]=="diamond" and pattern[2][0]=="diamond" and pattern[2][2]=="diamond" and
       pattern[1][1] is None and pattern[2][1] is None):
        return "diamond_gear"
    if(pattern[0][0]=="diamond" and pattern[0][1]=="diamond" and pattern[0][2]=="diamond" and
       pattern[1][0]=="diamond" and pattern[1][2]=="diamond" and
       pattern[1][1] is None and pattern[2][0] is None and pattern[2][1] is None and pattern[2][2] is None):
        return "diamond_helmet"
    if(pattern[0][0]=="wood" and pattern[0][1]=="wood" and pattern[0][2]=="wood" and
       pattern[1][0]=="wood" and pattern[1][2]=="wood" and
       pattern[1][1] is None and pattern[2][0] is None and pattern[2][1] is None and pattern[2][2] is None):
        return "wood_gear"
    if(pattern[0][0]=="stone" and pattern[0][1]=="stone" and pattern[0][2]=="stone" and
       pattern[1][0]=="stone" and pattern[1][2]=="stone" and
       pattern[1][1] is None and pattern[2][0] is None and pattern[2][1] is None and pattern[2][2] is None):
        return "stone_gear"
    if(pattern[0][0]=="coal" and pattern[0][1]=="coal" and pattern[0][2]=="coal" and
       pattern[1][0]=="coal" and pattern[1][2]=="coal" and
       pattern[1][1] is None and pattern[2][0] is None and pattern[2][1] is None and pattern[2][2] is None):
        return "coal_gear"
    if(pattern[0][0]=="diamond" and pattern[0][2]=="diamond" and
       pattern[1][1]=="diamond" and
       pattern[2][0]=="diamond" and pattern[2][2]=="diamond" and
       pattern[0][1] is None and pattern[1][0] is None and pattern[1][2] is None and
       pattern[2][1] is None):
        return "prism_shatterer"
    if(pattern[1][1]=="prism_shatterer" and
       pattern[0][0]=="diamond" and pattern[0][1]=="diamond" and pattern[0][2]=="diamond" and
       pattern[1][0]=="diamond" and pattern[1][2]=="diamond" and
       pattern[2][0]=="diamond" and pattern[2][1]=="diamond" and pattern[2][2]=="diamond"):
        return "portal_key"
    if(pattern[0][0]=="time_prism" and pattern[0][2]=="time_prism" and
       pattern[1][1]=="time_prism" and
       pattern[2][0]=="time_prism" and pattern[2][2]=="time_prism" and
       pattern[0][1] is None and pattern[1][0] is None and pattern[1][2] is None and
       pattern[2][1] is None):
        return "time_collapse"
    if(pattern[0][0]=="time_prism" and pattern[0][1]=="time_prism" and pattern[0][2]=="time_prism" and
       pattern[1][0]=="time_prism" and pattern[1][2]=="time_prism" and pattern[2][0]=="time_prism" and pattern[2][2]=="time_prism" and
       pattern[1][1] is None and pattern[2][1] is None):
        return "time_gear"
    if(pattern[0][1]=="coal" and
       pattern[1][1]=="wood" and
       pattern[0][0] is None and pattern[0][2] is None and
       pattern[1][0] is None and pattern[1][2] is None and
       pattern[2][0] is None and pattern[2][1] is None and pattern[2][2] is None):
        return "torch"
    return None

yuriAK={"grass":0,"dirt":0,"stone":0,"wood":0,"leaves":0,"bedrock":0,"tnt":0,"coal":0,"iron":0,"coal_block":0,"iron_block":0,"helmet":0,"diamond":0,"diamond_helmet":0,"wood_gear":0,"stone_gear":0,"coal_gear":0,"iron_gear":0,"diamond_gear":0,"portal_key":0,"time_prism":0,"time_gear":0,"time_collapse":0,"prism_shatterer":0,"torch":0}
yuriAL=["grass","dirt","stone","wood","leaves","bedrock","tnt","coal","iron","coal_block","iron_block","helmet","diamond","diamond_helmet","wood_gear","stone_gear","coal_gear","iron_gear","diamond_gear","portal_key","time_prism","time_gear","time_collapse","prism_shatterer","torch"]
yuriEB=9
yuriEC=[pygame.Rect(10+i*60,yuriB-60,50,50) for i in range(yuriEB)]
yuriED=["sword"]+[None]*8
yuriEE=0

yuriDX_inv=[pygame.Surface((d.width,d.height),pygame.SRCALPHA) for d in yuriEC]
for s in yuriDX_inv:s.fill((255,255,255,80))

yuriAO=[]
yuriAP=30
yuriAQ=2
yuriAEILE=0.1

def yuriAR(x,y,chunk=None):
    yuriAO.append({"rect":pygame.Rect(x,y,yuriAP,yuriAP),"health":10,"chunk":chunk})

yuriAR(500,0,chunk=0)

def yuriAZ(a,b,c,d):return(a+c)//yuriC,(b+d)//yuriC
def yuriBE(a,b,c,d,e):return((a-c)**2+(b-d)**2)**0.5<e

def yuriEF(col,h):
    if random.random()<0.15:
        tree_h=random.randint(4,7)
        for ty in range(h-tree_h,h):
            yuriR[(col,ty)]="wood"
        for lx in range(col-2,col+3):
            if lx in yuriS:
                for ly in range(h-tree_h-2,h-tree_h+1):
                    if abs(lx-col)<=2 and not(lx==col and ly>=h-tree_h):
                        yuriR[(lx,ly)]="leaves"

def yuriBK(col):
    if col in yuriS:
        return
    yuriS.add(col)
    h = 8 + random.randint(-1,1)
    yuriR[(col,h)] = "grass"
    for y in range(h+1,h+4):
        yuriR[(col,y)] = "dirt"
    for y in range(h+4,50):
        if y>35 and random.random()<0.01:
            yuriR[(col,y)]="diamond"
        elif random.random()<0.05:
            yuriR[(col,y)]="coal"
        elif random.random()<0.03:
            yuriR[(col,y)]="iron"
        else:
            yuriR[(col,y)] = "stone"
    for y in range(50,53):
        yuriR[(col,y)] = "bedrock"
    yuriEF(col,h)
    if random.random() < yuriAEILE:
        spawn_y = h * yuriC - yuriAP
        yuriAR(col * yuriC, spawn_y, chunk=col)

def yuriBO(x):return x//yuriU

def yuriDIM_GEN_COL(col):
    if col in yuriDIM_GEN:return
    yuriDIM_GEN.add(col)
    chunk=col//yuriU
    rng=random.Random(chunk*9999+col*31)
    period=chunk%5
    if period==0:
        h=8+rng.randint(-3,3)
        yuriDIM_BLOCKS[(col,h)]="grass"
        for y in range(h+1,h+4):yuriDIM_BLOCKS[(col,y)]="dirt"
        for y in range(h+4,50):
            if rng.random()<0.005:yuriDIM_BLOCKS[(col,y)]="time_prism"
            elif rng.random()<0.03:yuriDIM_BLOCKS[(col,y)]="coal"
            else:yuriDIM_BLOCKS[(col,y)]="stone"
        for y in range(50,53):yuriDIM_BLOCKS[(col,y)]="bedrock"
    elif period==1:
        for gap_y in range(3,15):
            if rng.random()<0.3:continue
            yuriDIM_BLOCKS[(col,gap_y)]="stone"
        h=12+rng.randint(-2,2)
        for y in range(h,50):
            if rng.random()<0.005:yuriDIM_BLOCKS[(col,y)]="time_prism"
            elif rng.random()<0.04:yuriDIM_BLOCKS[(col,y)]="iron"
            else:yuriDIM_BLOCKS[(col,y)]="stone"
        for y in range(50,53):yuriDIM_BLOCKS[(col,y)]="bedrock"
    elif period==2:
        h=6+rng.randint(-4,4)
        yuriDIM_BLOCKS[(col,h)]="dirt"
        for y in range(h+1,h+3):yuriDIM_BLOCKS[(col,y)]="dirt"
        for y in range(h+3,50):
            if rng.random()<0.005:yuriDIM_BLOCKS[(col,y)]="time_prism"
            elif rng.random()<0.04:yuriDIM_BLOCKS[(col,y)]="diamond"
            else:yuriDIM_BLOCKS[(col,y)]="stone"
        for y in range(50,53):yuriDIM_BLOCKS[(col,y)]="bedrock"
        if rng.random()<0.4:
            for ty in range(h-rng.randint(3,6),h):
                yuriDIM_BLOCKS[(col,ty)]="wood"
    elif period==3:
        for y in range(5,50):
            if rng.random()<0.4:
                yuriDIM_BLOCKS[(col,y)]="stone"
            if rng.random()<0.005:yuriDIM_BLOCKS[(col,y)]="time_prism"
        for y in range(50,53):yuriDIM_BLOCKS[(col,y)]="bedrock"
    elif period==4:
        h=10+rng.randint(-2,2)
        yuriDIM_BLOCKS[(col,h)]="grass"
        for y in range(h+1,h+5):yuriDIM_BLOCKS[(col,y)]="dirt"
        for y in range(h+5,50):
            if rng.random()<0.008:yuriDIM_BLOCKS[(col,y)]="time_prism"
            elif rng.random()<0.06:yuriDIM_BLOCKS[(col,y)]="diamond"
            elif rng.random()<0.05:yuriDIM_BLOCKS[(col,y)]="iron"
            else:yuriDIM_BLOCKS[(col,y)]="stone"
        for y in range(50,53):yuriDIM_BLOCKS[(col,y)]="bedrock"

def yuriBQ(ch):
    if ch in yuriT:
        return
    yuriT.add(ch)
    for x in range(ch*yuriU,ch*yuriU+yuriU):
        if not any((x,y) in yuriR for y in range(200)):
            yuriBK(x)

def yuriBT(cur):
    old_chunks = [c for c in yuriT if abs(c-cur) > 3]
    for c in old_chunks:
        yuriT.remove(c)
        yuriAO[:] = [e for e in yuriAO if e.get("chunk") != c]

def yuriNEARBLOCKS():
    active=yuriDIM_BLOCKS if yuriFT else yuriR
    px=yuriZ.centerx//yuriC
    py=yuriZ.centery//yuriC
    for x in range(px-2,px+3):
        for y in range(py-3,py+4):
            if (x,y) in active and active[(x,y)]!="torch": yield (x,y)

def yuriBZ(n):return f"worlds/{n}.json"

def yuriCB():
    if not yuriV:return
    data={
        "blocks":{f"{x},{y}":t for(x,y),t in yuriR.items()},
        "generated_columns":list(yuriS),
        "player":[yuriZ.x,yuriZ.y],
        "inventory":yuriAK,
        "level":yuriAC,
        "xp":yuriAD,
        "health":yuriAF,
        "max_health":yuriAE,
        "player_name":yuriW,
        "enemies":[{"x":e["rect"].x,"y":e["rect"].y,"health":e["health"],"chunk":e.get("chunk")} for e in yuriAO],
        "hotbar":yuriED,
        "helmet_equipped":yuriEX,
        "armor_slot":yuriFF,
        "gear_tier":yuriFM
    }
    with open(yuriBZ(yuriV),"w") as f:json.dump(data,f)

def yuriCE(n):
    global yuriR,yuriS,yuriZ,yuriAK,yuriAC,yuriAD,yuriAF,yuriAE,yuriW,yuriT,yuriV,yuriAO,yuriED,yuriEX,yuriEY,yuriFF,yuriFI,yuriFJ,yuriX,yuriFM
    p=yuriBZ(n)
    if not os.path.exists(p):return
    with open(p) as f:data=json.load(f)
    blocks={tuple(map(int,k.split(","))):v for k,v in data["blocks"].items()}
    yuriR.update(blocks)
    yuriS=set(x for x,_ in blocks)
    yuriZ.x,yuriZ.y=data["player"]
    yuriAK=data["inventory"]
    for item in["grass","dirt","stone","wood","leaves","bedrock","tnt","coal","iron","coal_block","iron_block","helmet","diamond","diamond_helmet","wood_gear","stone_gear","coal_gear","iron_gear","diamond_gear","portal_key","time_prism","time_gear","time_collapse","prism_shatterer","torch"]:
        if item not in yuriAK:yuriAK[item]=0
    yuriAC=data["level"]
    yuriAD=data["xp"]
    yuriAF=data["health"]
    yuriAE=data["max_health"]
    yuriW=data.get("player_name","Player")
    yuriX=yuriW
    yuriED=data.get("hotbar",[None]*yuriEB)
    yuriEX=data.get("helmet_equipped",False)
    yuriFF=data.get("armor_slot",None)
    if yuriFF in ["wood_gear","stone_gear","coal_gear","iron_gear","diamond_gear","time_gear"]:
        yuriFM={"wood_gear":1,"stone_gear":2,"coal_gear":3,"iron_gear":4,"diamond_gear":5,"time_gear":6}.get(yuriFF,0)
    else:
        yuriFM=0
    if yuriFF=="time_gear":
        if yuriAE<110:yuriAE=10+100
    yuriFI=False
    if yuriFF=="diamond_helmet" or yuriFF=="iron_gear":
        yuriFI=True
    yuriEY=5 if yuriEX else 0
    yuriFJ=10 if yuriFI else 0
    if yuriFF and yuriAK.get(yuriFF,0)>0:
        yuriAK[yuriFF]-=1
    yuriV=n
    yuriAO=[]
    for e in data.get("enemies",[]):yuriAR(e["x"],e["y"],e.get("chunk"))

yuriCM="menu"
yuriLASTSAVE=0

while True:
    camx=yuriZ.centerx-yuriA//2
    camy=yuriZ.centery-yuriB//2

    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            yuriCB();pygame.quit();sys.exit()

        if e.type==pygame.KEYDOWN and e.key==pygame.K_F11:
            yuriEK=not yuriEK
            if yuriEK:
                yuriH=pygame.display.set_mode((0,0),pygame.FULLSCREEN)
                yuriA,yuriB=yuriH.get_size()
            else:
                yuriH=pygame.display.set_mode((900,500))
                yuriA,yuriB=900,500
            yuriEC=[pygame.Rect(10+i*60,yuriB-60,50,50) for i in range(yuriEB)]
            yuriDX_inv=[pygame.Surface((d.width,d.height),pygame.SRCALPHA) for d in yuriEC]
            for s in yuriDX_inv:s.fill((255,255,255,80))

        if yuriCM=="menu":
            if e.type==pygame.MOUSEBUTTONDOWN:
                mx,my=pygame.mouse.get_pos()
                text_box=pygame.Rect(yuriA//2-150,245,300,40)
                if text_box.collidepoint(mx,my):
                    yuriFK=True
                else:
                    yuriFK=False
            if e.type==pygame.KEYDOWN:
                if yuriFK:
                    if e.key==pygame.K_BACKSPACE:yuriX=yuriX[:-1]
                    elif e.key==pygame.K_RETURN:yuriFK=False
                    elif e.unicode.isprintable() and len(yuriX)<15:yuriX+=e.unicode
                elif not yuriFK:
                    if e.key==pygame.K_n:
                        yuriW=yuriX if yuriX.strip() else"Player"
                        yuriR.clear();yuriS.clear();yuriT.clear();yuriAO.clear()
                        yuriAR(500,0,chunk=0)
                        yuriV="world1"
                        yuriCB();yuriCM="game"
                    elif e.key==pygame.K_l:
                        if os.path.exists("worlds/world1.json"):
                            yuriCE("world1")
                            yuriCM="game"

        elif yuriCM=="game":
            if e.type==pygame.KEYDOWN:
                if yuriEZ:
                    if e.key==pygame.K_RETURN:
                        if yuriFA.strip():
                            if yuriFA.startswith("/"):
                                parts=yuriFA.split()
                                if parts[0]=="/tp" and len(parts)==3:
                                    try:
                                        tx,ty=int(parts[1]),int(parts[2])
                                        yuriZ.x,yuriZ.y=tx,ty
                                        yuriAA=0
                                        yuriFB.append({"msg":f"Teleported to ({tx}, {ty})","time":pygame.time.get_ticks()})
                                    except:
                                        yuriFB.append({"msg":"Error: /tp requires numbers","time":pygame.time.get_ticks()})
                                elif parts[0]=="/give" and len(parts)>=2:
                                    item=parts[1]
                                    amount=1
                                    if len(parts)==3:
                                        try:
                                            amount=int(parts[2])
                                        except:
                                            yuriFB.append({"msg":"Error: Amount must be a number","time":pygame.time.get_ticks()})
                                            yuriFA=""
                                            yuriEZ=False
                                            continue
                                    if item in yuriAK:
                                        yuriAK[item]+=amount
                                        if item not in yuriED and None in yuriED:
                                            yuriED[yuriED.index(None)]=item
                                        yuriFB.append({"msg":f"Gave {amount}x {item}","time":pygame.time.get_ticks()})
                                    else:
                                        yuriFB.append({"msg":f"Error: Unknown item '{item}'","time":pygame.time.get_ticks()})
                                else:
                                    yuriFB.append({"msg":"Unknown command","time":pygame.time.get_ticks()})
                            else:
                                yuriFB.append({"msg":f"<{yuriW}> {yuriFA}","time":pygame.time.get_ticks()})
                            if len(yuriFB)>10:yuriFB.pop(0)
                        yuriFA=""
                        yuriEZ=False
                    elif e.key==pygame.K_ESCAPE:
                        yuriFA=""
                        yuriEZ=False
                    elif e.key==pygame.K_BACKSPACE:
                        yuriFA=yuriFA[:-1]
                    elif e.unicode.isprintable() and len(yuriFA)<50:
                        yuriFA+=e.unicode
                else:
                    if e.key==pygame.K_t:
                        yuriEZ=True
                    elif e.key==pygame.K_i:
                        yuriFD=not yuriFD
                        if yuriFD:
                            for r in range(4):
                                for c in range(9):
                                    yuriFE[r][c]=None
                            slot_idx=0
                            for item,count in yuriAK.items():
                                if item=="helmet" and yuriFF=="helmet":
                                    continue
                                if item=="diamond_helmet" and yuriFF=="diamond_helmet":
                                    continue
                                if item=="wood_gear" and yuriFF=="wood_gear":
                                    continue
                                if item=="stone_gear" and yuriFF=="stone_gear":
                                    continue
                                if item=="coal_gear" and yuriFF=="coal_gear":
                                    continue
                                if item=="iron_gear" and yuriFF=="iron_gear":
                                    continue
                                if item=="diamond_gear" and yuriFF=="diamond_gear":
                                    continue
                                if item=="time_gear" and yuriFF=="time_gear":
                                    continue
                                if count>0 and item not in yuriED and item!="sword":
                                    remaining=count
                                    while remaining>0 and slot_idx<36:
                                        r=slot_idx//9
                                        c=slot_idx%9
                                        stack_size=min(remaining,64)
                                        yuriFE[r][c]={"item":item,"count":stack_size}
                                        remaining-=stack_size
                                        slot_idx+=1
                        else:
                            yuriFG=None
                            for r in range(4):
                                for c in range(9):
                                    if yuriFE[r][c]:
                                        if isinstance(yuriFE[r][c],dict):
                                            yuriAK[yuriFE[r][c]["item"]]=0
                            for r in range(4):
                                for c in range(9):
                                    if yuriFE[r][c] and isinstance(yuriFE[r][c],dict):
                                        yuriAK[yuriFE[r][c]["item"]]+=yuriFE[r][c]["count"]
                            if yuriFF=="helmet":
                                yuriAK["helmet"]+=1
                            elif yuriFF=="diamond_helmet":
                                yuriAK["diamond_helmet"]+=1
                            elif yuriFF=="wood_gear":
                                yuriAK["wood_gear"]+=1
                            elif yuriFF=="stone_gear":
                                yuriAK["stone_gear"]+=1
                            elif yuriFF=="coal_gear":
                                yuriAK["coal_gear"]+=1
                            elif yuriFF=="iron_gear":
                                yuriAK["iron_gear"]+=1
                            elif yuriFF=="diamond_gear":
                                yuriAK["diamond_gear"]+=1
                            elif yuriFF=="time_gear":
                                yuriAK["time_gear"]+=1
                    elif e.key==pygame.K_e:
                        yuriEP=not yuriEP
                        if not yuriEP:
                            for r in range(3):
                                for c in range(3):
                                    if yuriEQ[r][c]:
                                        yuriAK[yuriEQ[r][c]]+=1
                                        yuriEQ[r][c]=None
                    elif e.key==pygame.K_SPACE and yuriAB:yuriAA=yuriE
                    elif e.key==pygame.K_1:yuriEE=0
                    elif e.key==pygame.K_2:yuriEE=1
                    elif e.key in[pygame.K_3,pygame.K_4,pygame.K_5,pygame.K_6,pygame.K_7,pygame.K_8,pygame.K_9,pygame.K_0]:
                        yuriEE=[pygame.K_3,pygame.K_4,pygame.K_5,pygame.K_6,pygame.K_7,pygame.K_8,pygame.K_9,pygame.K_0].index(e.key)+2

            if e.type==pygame.MOUSEBUTTONDOWN and not yuriEZ:
                mx,my=pygame.mouse.get_pos()
                bx,by=yuriAZ(mx,my,camx,camy)

                if yuriFD:
                    inv_x=yuriA//2-270
                    inv_y=yuriB//2-150
                    for r in range(4):
                        for c in range(9):
                            cell=pygame.Rect(inv_x+c*60,inv_y+r*60,55,55)
                            if cell.collidepoint(mx,my):
                                if e.button==1:
                                    if isinstance(yuriFE[r][c],str):
                                        yuriFE[r][c]={"item":yuriFE[r][c],"count":1}
                                    if yuriFG is None:
                                        yuriFG=yuriFE[r][c]
                                        yuriFE[r][c]=None
                                    elif yuriFE[r][c] is None:
                                        yuriFE[r][c]=yuriFG
                                        yuriFG=None
                                    elif isinstance(yuriFG,dict) and yuriFE[r][c]["item"]==yuriFG["item"]:
                                        total=yuriFE[r][c]["count"]+yuriFG["count"]
                                        if total<=64:
                                            yuriFE[r][c]["count"]=total
                                            yuriFG=None
                                        else:
                                            yuriFE[r][c]["count"]=64
                                            yuriFG["count"]=total-64
                                    else:
                                        yuriFE[r][c],yuriFG=yuriFG,yuriFE[r][c]
                                elif e.button==3 and yuriFG and yuriFE[r][c] is None:
                                    if isinstance(yuriFG,dict):
                                        yuriFE[r][c]={"item":yuriFG["item"],"count":1}
                                        yuriFG["count"]-=1
                                        if yuriFG["count"]<=0:yuriFG=None
                    for i in range(9):
                        hb=pygame.Rect(inv_x+i*60,inv_y+260,55,55)
                        if hb.collidepoint(mx,my):
                            if e.button==1:
                                if yuriFG is None:
                                    if yuriED[i] and yuriED[i]!="sword":
                                        item_name=yuriED[i]
                                        count=yuriAK.get(item_name,0)
                                        if count>0:
                                            yuriFG={"item":item_name,"count":count}
                                            yuriAK[item_name]=0
                                            yuriED[i]=None
                                    elif yuriED[i]=="sword":
                                        yuriFG="sword"
                                        yuriED[i]=None
                                else:
                                    if isinstance(yuriFG,dict):
                                        if yuriED[i] is None or yuriED[i]=="sword":
                                            yuriED[i]=yuriFG["item"]
                                            yuriAK[yuriFG["item"]]+=yuriFG["count"]
                                            yuriFG=None
                                        else:
                                            old_name=yuriED[i]
                                            old_count=yuriAK.get(old_name,0)
                                            yuriED[i]=yuriFG["item"]
                                            yuriAK[yuriFG["item"]]+=yuriFG["count"]
                                            if old_count>0:
                                                yuriFG={"item":old_name,"count":old_count}
                                                yuriAK[old_name]=0
                                            else:
                                                yuriFG=None
                                    elif yuriFG=="sword":
                                        if yuriED[i]:
                                            yuriED[i],yuriFG="sword",yuriED[i]
                                        else:
                                            yuriED[i]="sword"
                                            yuriFG=None
                                    else:
                                        yuriED[i],yuriFG=yuriFG,yuriED[i]
                    armor=pygame.Rect(inv_x-80,inv_y+60,55,55)
                    if armor.collidepoint(mx,my):
                        if e.button==1:
                            if yuriFG is None:
                                if yuriFF:
                                    yuriFG=yuriFF
                                    old_gear=yuriFF
                                    old_tier=yuriFM
                                    yuriFF=None
                                    yuriFM=0
                                    if old_tier==1:
                                        yuriEX=False
                                        yuriAE-=5
                                        if yuriAF>yuriAE:yuriAF=yuriAE
                                    elif old_tier==2:
                                        yuriFI=False
                                        yuriAE-=10
                                        if yuriAF>yuriAE:yuriAF=yuriAE
                                    elif old_gear in ["diamond_gear"]:
                                        yuriAE-=15
                                        if yuriAF>yuriAE:yuriAF=yuriAE
                                    elif old_gear=="time_gear":
                                        yuriAE-=100
                                        if yuriAF>yuriAE:yuriAF=yuriAE
                            else:
                                held_item=yuriFG["item"] if isinstance(yuriFG,dict) else yuriFG
                                if held_item in["helmet","diamond_helmet","wood_gear","stone_gear","coal_gear","iron_gear","diamond_gear","time_gear"]:
                                    if yuriFF:
                                        old_gear=yuriFF
                                        old_tier=yuriFM
                                        yuriFF=held_item
                                        yuriFG=old_gear
                                        new_tier=0
                                        if held_item in ["wood_gear","stone_gear","coal_gear","iron_gear","diamond_gear"]:
                                            new_tier={"wood_gear":1,"stone_gear":2,"coal_gear":3,"iron_gear":4,"diamond_gear":5,"time_gear":6}.get(held_item,0)
                                        elif held_item in ["helmet","diamond_helmet"]:
                                            new_tier=0
                                        yuriFM=new_tier
                                        if old_gear in ["helmet","wood_gear","stone_gear","coal_gear"]:
                                            yuriEX=False
                                            yuriAE-=5
                                            if yuriAF>yuriAE:yuriAF=yuriAE
                                        elif old_gear in ["diamond_helmet","iron_gear"]:
                                            yuriFI=False
                                            yuriAE-=10
                                            if yuriAF>yuriAE:yuriAF=yuriAE
                                        elif old_gear=="diamond_gear":
                                            yuriAE-=15
                                            if yuriAF>yuriAE:yuriAF=yuriAE
                                        elif old_gear=="time_gear":
                                            yuriAE-=100
                                            if yuriAF>yuriAE:yuriAF=yuriAE
                                        if held_item in ["helmet","wood_gear","stone_gear","coal_gear"]:
                                            yuriEX=True
                                            yuriAE+=5
                                            yuriAF+=5
                                        elif held_item in ["diamond_helmet","iron_gear"]:
                                            yuriFI=True
                                            yuriAE+=10
                                            yuriAF+=10
                                        elif held_item=="diamond_gear":
                                            yuriAE+=15
                                            yuriAF+=15
                                        elif held_item=="time_gear":
                                            yuriAE+=100
                                            yuriAF+=100
                                    else:
                                        yuriFF=held_item
                                        yuriFG=None
                                        new_tier=0
                                        if held_item in ["wood_gear","stone_gear","coal_gear","iron_gear","diamond_gear"]:
                                            new_tier={"wood_gear":1,"stone_gear":2,"coal_gear":3,"iron_gear":4,"diamond_gear":5,"time_gear":6}.get(held_item,0)
                                        yuriFM=new_tier
                                        if held_item in ["helmet","wood_gear","stone_gear","coal_gear"]:
                                            yuriEX=True
                                            yuriAE+=5
                                            yuriAF+=5
                                        elif held_item in ["diamond_helmet","iron_gear"]:
                                            yuriFI=True
                                            yuriAE+=10
                                            yuriAF+=10
                                        elif held_item=="diamond_gear":
                                            yuriAE+=15
                                            yuriAF+=15
                                        elif held_item=="time_gear":
                                            yuriAE+=100
                                            yuriAF+=100
                                        if new_tier==1:
                                            yuriEX=True
                                            yuriAE+=5
                                            yuriAF+=5
                                        elif new_tier==2:
                                            yuriFI=True
                                            yuriAE+=10
                                            yuriAF+=10
                    continue

                if yuriEP:
                    grid_x=yuriA//2-90
                    grid_y=yuriB//2-90
                    for r in range(3):
                        for c in range(3):
                            cell_rect=pygame.Rect(grid_x+c*60,grid_y+r*60,55,55)
                            if cell_rect.collidepoint(mx,my):
                                if e.button==1 and yuriED[yuriEE] and yuriED[yuriEE]!="sword" and yuriED[yuriEE]!="tnt" and yuriED[yuriEE]!="helmet" and yuriED[yuriEE]!="diamond_helmet" and yuriED[yuriEE]!="coal_block" and yuriED[yuriEE]!="iron_block" and yuriED[yuriEE]!="wood_gear" and yuriED[yuriEE]!="stone_gear" and yuriED[yuriEE]!="coal_gear" and yuriED[yuriEE]!="iron_gear" and yuriED[yuriEE]!="diamond_gear" and yuriED[yuriEE]!="portal_key":
                                    if yuriAK[yuriED[yuriEE]]>0:
                                        if yuriEQ[r][c]:yuriAK[yuriEQ[r][c]]+=1
                                        yuriEQ[r][c]=yuriED[yuriEE]
                                        yuriAK[yuriED[yuriEE]]-=1
                                        if yuriAK[yuriED[yuriEE]]<=0:yuriED[yuriEE]=None
                                elif e.button==3 and yuriEQ[r][c]:
                                    yuriAK[yuriEQ[r][c]]+=1
                                    yuriEQ[r][c]=None
                    craft_btn=pygame.Rect(yuriA//2-50,yuriB//2+100,100,40)
                    if craft_btn.collidepoint(mx,my):
                        result=yuriES()
                        print(f"Crafting grid: {yuriEQ}")
                        print(f"Result: {result}")
                        if result:
                            for r in range(3):
                                for c in range(3):yuriEQ[r][c]=None
                            yuriAK[result]+= 6 if result=="torch" else 1
                            if result not in yuriED and None in yuriED:
                                yuriED[yuriED.index(None)]=result
                else:
                    if e.button==1 and yuriED[yuriEE]=="sword":
                        for en in yuriAO[:]:
                            if yuriBE(yuriZ.centerx,yuriZ.centery,en["rect"].centerx,en["rect"].centery,yuriG):
                                en["health"]-=5
                                if en["health"]<=0:
                                    yuriAO.remove(en);yuriAD+=5
                                    while yuriAD>=yuriAG(yuriAC):
                                        yuriAD-=yuriAG(yuriAC);yuriAC+=1;yuriAE+=2;yuriAF=yuriAE

                    if e.button==1 and yuriED[yuriEE]!="tnt" and yuriED[yuriEE]!="helmet" and yuriED[yuriEE]!="diamond_helmet":
                        active_b=yuriDIM_BLOCKS if yuriFT else yuriR
                        if(bx,by)in active_b and active_b[(bx,by)]!="bedrock":
                            block_type=active_b[(bx,by)]
                            held_tier={"wood_gear":1,"stone_gear":2,"coal_gear":3,"iron_gear":4,"diamond_gear":5,"time_gear":6}.get(yuriED[yuriEE],0)
                            effective_tier=max(yuriFM,held_tier)
                            can_break=block_type=="time_prism"
                            if not can_break:
                                for tier in range(effective_tier+1):
                                    if block_type in yuriFN.get(tier,[]):
                                        can_break=True;break
                            if can_break:
                                t=active_b[(bx,by)]
                                if t not in yuriAK:yuriAK[t]=0
                                yuriAK[t]+=1;del active_b[(bx,by)]
                                if t not in yuriED and None in yuriED:yuriED[yuriED.index(None)]=t

                    if e.button==3 and yuriED[yuriEE] and yuriED[yuriEE]!="sword":
                        if yuriED[yuriEE]=="time_collapse" and yuriAK["time_collapse"]>0 and yuriFT and not yuriDIM_COLLAPSE:
                            yuriDIM_COLLAPSE=True
                            yuriDIM_COLLAPSE_TIMER=pygame.time.get_ticks()
                            yuriDIM_COLLAPSE_PHASE=0
                            yuriAK["time_collapse"]-=1
                            if yuriAK["time_collapse"]<=0:yuriED[yuriEE]=None
                        elif yuriED[yuriEE]=="prism_shatterer" and yuriAK["prism_shatterer"]>0 and not yuriFT:
                            yuriPEEK=True
                            yuriPEEK_TIMER=pygame.time.get_ticks()
                        elif yuriED[yuriEE]=="portal_key" and yuriAK["portal_key"]>0 and not yuriFT:
                            px_block=(yuriZ.right//yuriC)+1
                            py_block=yuriZ.bottom//yuriC
                            portal_rect=pygame.Rect(px_block*yuriC,(py_block-3)*yuriC,yuriC*2,yuriC*3)
                            yuriFU={"x":px_block*yuriC,"y":(py_block-3)*yuriC,"rect":portal_rect}
                            yuriAK["portal_key"]-=1
                            if yuriAK["portal_key"]<=0:yuriED[yuriEE]=None
                        elif yuriED[yuriEE]=="tnt" and yuriAK["tnt"]>0 and not yuriFT and(bx,by)not in yuriR:
                            yuriER.append({"x":bx*yuriC,"y":by*yuriC,"time":pygame.time.get_ticks()})
                            yuriAK["tnt"]-=1
                            if yuriAK["tnt"]<=0:yuriED[yuriEE]=None
                        elif yuriED[yuriEE]!="tnt" and yuriED[yuriEE]!="helmet" and yuriED[yuriEE]!="diamond_helmet" and yuriED[yuriEE]!="coal_block" and yuriED[yuriEE]!="iron_block" and yuriED[yuriEE]!="wood_gear" and yuriED[yuriEE]!="stone_gear" and yuriED[yuriEE]!="coal_gear" and yuriED[yuriEE]!="iron_gear" and yuriED[yuriEE]!="diamond_gear" and yuriED[yuriEE]!="portal_key" and yuriED[yuriEE]!="prism_shatterer" and yuriED[yuriEE]!="time_collapse" and yuriAK.get(yuriED[yuriEE],0)>0 and(bx,by)not in(yuriDIM_BLOCKS if yuriFT else yuriR):
                            active_place=yuriDIM_BLOCKS if yuriFT else yuriR
                            active_place[(bx,by)]=yuriED[yuriEE];yuriAK[yuriED[yuriEE]]-=1
                            if yuriAK[yuriED[yuriEE]]<=0:yuriED[yuriEE]=None

    if yuriCM=="menu":
        yuriH.fill((20,20,20))
        yuriH.blit(yuriJ.render("Sandbox Game",True,(255,255,255)),(yuriA//2-80,150))
        yuriH.blit(yuriJ.render("Enter Your Name:",True,(255,255,255)),(yuriA//2-150,210))

        text_box=pygame.Rect(yuriA//2-150,245,300,40)
        pygame.draw.rect(yuriH,(60,60,60),text_box)
        if yuriFK:
            pygame.draw.rect(yuriH,(255,255,0),text_box,3)
        else:
            pygame.draw.rect(yuriH,(150,150,150),text_box,2)

        display_text=yuriX if yuriX else"Click to type..."
        text_color=(255,255,255) if yuriX else (128,128,128)
        name_render=yuriJ.render(display_text,True,text_color)
        yuriH.blit(name_render,(text_box.x+10,text_box.y+10))

        if yuriFK and pygame.time.get_ticks()%1000<500:
            cursor_x=text_box.x+10+name_render.get_width()+(0 if yuriX else 0)
            pygame.draw.line(yuriH,(255,255,255),(cursor_x,text_box.y+8),(cursor_x,text_box.y+32),2)

        yuriH.blit(yuriJ.render("Press N - New World",True,(255,255,255)),(yuriA//2-110,320))
        yuriH.blit(yuriJ.render("Press L - Load First World",True,(255,255,255)),(yuriA//2-110,360))
        pygame.display.flip();yuriI.tick(60);continue

    for tnt in yuriER[:]:
        if pygame.time.get_ticks()-tnt["time"]>3000:
            yuriER.remove(tnt)
            tx,ty=tnt["x"]//yuriC,tnt["y"]//yuriC
            for ex in range(tx-3,tx+4):
                for ey in range(ty-3,ty+4):
                    if((ex-tx)**2+(ey-ty)**2)**0.5<=3.5:
                        if(ex,ey)in yuriR and yuriR[(ex,ey)]!="bedrock":
                            yuriAK[yuriR[(ex,ey)]]+=1
                            del yuriR[(ex,ey)]

    cur=yuriBO(yuriZ.centerx//yuriC)
    if yuriFT:
        for c in range(cur-2,cur+3):
            for col in range(c*yuriU,c*yuriU+yuriU):
                yuriDIM_GEN_COL(col)
    else:
        for c in range(cur-2,cur+3):yuriBQ(c)
        yuriBT(cur)

    if not yuriFT and pygame.time.get_ticks()-yuriLASTSAVE>30000:
        yuriCB();yuriLASTSAVE=pygame.time.get_ticks()

    px=yuriZ.centerx//yuriC
    py=yuriZ.centery//yuriC
    visible=[]
    active_blocks=yuriDIM_BLOCKS if yuriFT else yuriR
    RW,RH=22,17
    for x in range(px-RW,px+RW):
        for y in range(py-RH,py+RH):
            if (x,y) in active_blocks:visible.append((x,y,active_blocks[(x,y)]))

    yuriLIGHT={}

    seeds={}
    for x in range(px-RW,px+RW):
        for y in range(py-RH,py+RH):
            if (x,y) in active_blocks:
                seeds[(x,y)]=255
                break

            seeds[(x,y)]=255 if (x,y) not in active_blocks else 0

    FALLOFF=38
    queue=deque()
    light_map={}
    for (x,y),lv in seeds.items():
        if lv>0 and (x,y) not in active_blocks:
            if light_map.get((x,y),0)<lv:
                light_map[(x,y)]=lv
                queue.append((x,y,lv))

    for x in range(px-RW,px+RW):
        for y in range(py-RH,py+RH):
            if active_blocks.get((x,y))=="torch":
                yuriLIGHT[(x,y)]=220
                for nx,ny in((x,y-1),(x-1,y),(x+1,y),(x,y+1)):
                    if(nx,ny) not in active_blocks:
                        if light_map.get((nx,ny),0)<220:
                            light_map[(nx,ny)]=220
                            queue.append((nx,ny,220))

    while queue:
        cx,cy,cl=queue.popleft()
        for nx,ny in((cx,cy+1),(cx-1,cy),(cx+1,cy),(cx,cy-1)):
            if abs(nx-px)>RW+2 or abs(ny-py)>RH+2:continue
            nl=cl-FALLOFF
            if nl<=20:continue
            if(nx,ny) not in active_blocks:
                if light_map.get((nx,ny),0)<nl:
                    light_map[(nx,ny)]=nl
                    queue.append((nx,ny,nl))
            else:

                face_light=nl-10
                if yuriLIGHT.get((nx,ny),0)<face_light:
                    yuriLIGHT[(nx,ny)]=face_light

    for x in range(px-RW,px+RW):
        depth=0
        blocked=False
        for y in range(py-RH,py+RH):
            if(x,y) in active_blocks:
                if not blocked:
                    if yuriLIGHT.get((x,y),0)<240:
                        yuriLIGHT[(x,y)]=240
                    blocked=True
                else:
                    depth+=1
                    fallback=max(20,240-depth*30)
                    if yuriLIGHT.get((x,y),0)<fallback:
                        yuriLIGHT[(x,y)]=fallback

    _dark_cache={}
    def get_dark(alpha):
        if alpha not in _dark_cache:
            s2=pygame.Surface((yuriC,yuriC),pygame.SRCALPHA)
            s2.fill((0,0,0,alpha))
            _dark_cache[alpha]=s2
        return _dark_cache[alpha]

    if not yuriEZ and not yuriFD:
        keys=pygame.key.get_pressed()
        dx=(-yuriF if keys[pygame.K_a]else 0)+(yuriF if keys[pygame.K_d]else 0)
        yuriZ.x+=dx

    for x,y in yuriNEARBLOCKS():
        r=pygame.Rect(x*yuriC,y*yuriC,yuriC,yuriC)
        if yuriZ.colliderect(r):
            if dx<0:yuriZ.left=r.right
            if dx>0:yuriZ.right=r.left

    if not yuriEZ and not yuriFD and keys[pygame.K_SPACE]and yuriAB:yuriAA=yuriE
    yuriAA+=yuriD;yuriZ.y+=yuriAA

    yuriAB=False
    for x,y in yuriNEARBLOCKS():
        r=pygame.Rect(x*yuriC,y*yuriC,yuriC,yuriC)
        if yuriZ.colliderect(r):
            if yuriAA>0:yuriZ.bottom=r.top;yuriAA=0;yuriAB=True
            elif yuriAA<0:yuriZ.top=r.bottom;yuriAA=0

    for en in yuriAO:
        r=en["rect"]
        if not yuriFT:
            if "vy" not in en:en["vy"]=0
            if "on_ground" not in en:en["on_ground"]=False
            if "hop_timer" not in en:en["hop_timer"]=0

            en["vy"]+=yuriD

            dist=abs(r.x-yuriZ.x)
            if dist<400:
                direction=1 if yuriZ.x>r.x else -1
                if en["on_ground"]:
                    now=pygame.time.get_ticks()
                    if now-en["hop_timer"]>600:
                        en["vy"]=yuriE*0.8
                        r.x+=direction*yuriC
                        en["hop_timer"]=now

            r.y+=int(en["vy"])

            en["on_ground"]=False
            ex=r.centerx//yuriC
            ey=r.centery//yuriC
            for bx2 in range(ex-2,ex+3):
                for by2 in range(ey-2,ey+3):
                    if(bx2,by2)in yuriR:
                        br=pygame.Rect(bx2*yuriC,by2*yuriC,yuriC,yuriC)
                        if r.colliderect(br):
                            if en["vy"]>0:
                                r.bottom=br.top
                                en["vy"]=0
                                en["on_ground"]=True
                            elif en["vy"]<0:
                                r.top=br.bottom
                                en["vy"]=0

            if yuriZ.colliderect(r):
                yuriAF-=0.2
                if yuriAF<=0:
                    yuriZ.x,yuriZ.y=yuriY;yuriAA=0
                    yuriAK={k:0 for k in yuriAK}
                    yuriAC=1;yuriAD=0;yuriAE=10;yuriAF=yuriAE

    if yuriFU and not yuriFT:
        if yuriZ.colliderect(yuriFU["rect"]):
            yuriFT=True
            yuriDIM_PLAYER_X=yuriZ.x
            yuriDIM_PLAYER_Y=yuriZ.y
            yuriZ.x=500
            yuriZ.y=0
            yuriAA=0
            yuriFV=[500+yuriC*6,0]
            yuriFB.append({"msg":"Entered the 4th dimension.","time":pygame.time.get_ticks()})

    if yuriFT:
        now=pygame.time.get_ticks()

        if yuriDIM_COLLAPSE:
            elapsed=now-yuriDIM_COLLAPSE_TIMER
            if elapsed<3000:
                yuriDIM_COLLAPSE_PHASE=elapsed//100
                yuriDIM_BG_COLOR=(
                    random.randint(0,255),
                    random.randint(0,255),
                    random.randint(0,255)
                )
            elif elapsed<3500:
                all_positions=list(yuriDIM_BLOCKS.keys())
                all_types=[yuriDIM_BLOCKS[k] for k in all_positions]
                random.shuffle(all_types)
                yuriDIM_BLOCKS.clear()
                for pos,t in zip(all_positions,all_types):
                    yuriDIM_BLOCKS[pos]=t
                yuriDIM_COLLAPSE=False
                yuriDIM_BG_COLOR=(15,0,30)
            else:
                yuriDIM_COLLAPSE=False

        if now-yuriDIM_FLASH_TIME>50000:
            yuriDIM_FLASH_TIME=now
            flash_options=[(15,0,30),(30,0,0),(0,30,0),(0,0,40),(40,20,0),(20,0,40),(0,30,30)]
            yuriDIM_BG_COLOR=random.choice(flash_options)

        if yuriDIM_COLLAPSE:
            shake_x=random.randint(-8,8)
            shake_y=random.randint(-8,8)
        else:
            shake_x=0
            shake_y=0

        yuriH.fill(yuriDIM_BG_COLOR)
        if len(yuriDIM_PARTICLES)<120:
            yuriDIM_PARTICLES.append({
                "x":random.randint(0,yuriA),
                "y":random.randint(0,yuriB),
                "size":random.randint(1,3),
                "speed":random.uniform(0.2,1.0),
                "alpha":random.randint(100,255)
            })
        for p in yuriDIM_PARTICLES:
            p["y"]+=p["speed"]
            p["alpha"]-=0.3
            if p["y"]>yuriB or p["alpha"]<=0:
                p["x"]=random.randint(0,yuriA)
                p["y"]=0
                p["alpha"]=random.randint(150,255)
                p["speed"]=random.uniform(0.2,1.0)
            a=max(0,min(255,int(p["alpha"])))
            s=pygame.Surface((p["size"],p["size"]),pygame.SRCALPHA)
            s.fill((255,255,255,a))
            yuriH.blit(s,(int(p["x"]),int(p["y"])))
    else:
        shake_x=0
        shake_y=0
        yuriH.fill(yuriK)

    for x,y,t in visible:
        bx_draw=x*yuriC-camx+(shake_x if yuriFT else 0)
        by_draw=y*yuriC-camy+(shake_y if yuriFT else 0)
        s=yuriC

        if t=="time_prism":
            pygame.draw.rect(yuriH,(20,20,20),(bx_draw,by_draw,s,s))
            prism_colors=[(255,0,0),(0,255,0),(0,0,255),(255,255,0),(255,0,255),(0,255,255),(255,128,0),(128,0,255)]
            cell=s//4
            for pi in range(4):
                for pj in range(4):
                    pc2=prism_colors[(pi*4+pj+(pygame.time.get_ticks()//300))%len(prism_colors)]
                    pygame.draw.rect(yuriH,pc2,(bx_draw+pi*cell,by_draw+pj*cell,cell,cell))

        elif t=="grass":
            pygame.draw.rect(yuriH,(120,80,40),(bx_draw,by_draw,s,s))
            pygame.draw.rect(yuriH,(60,180,75),(bx_draw,by_draw,s,s//3))
            pygame.draw.rect(yuriH,(80,200,90),(bx_draw+2,by_draw+2,s-4,s//3-4))
            for gx in range(3):
                pygame.draw.rect(yuriH,(40,160,55),(bx_draw+4+gx*8,by_draw+2,3,s//3-2))
            pygame.draw.rect(yuriH,(100,65,30),(bx_draw+2,by_draw+s//3+2,s-4,s-s//3-4))
            pygame.draw.line(yuriH,(90,55,25),(bx_draw+s//3,by_draw+s//3+2),(bx_draw+s//3,by_draw+s-2))
            pygame.draw.line(yuriH,(90,55,25),(bx_draw+2*s//3,by_draw+s//3+4),(bx_draw+2*s//3,by_draw+s-2))
            pygame.draw.rect(yuriH,(50,160,65),(bx_draw,by_draw,s,2))
            pygame.draw.rect(yuriH,(80,200,95),(bx_draw,by_draw,2,s//3))

        elif t=="dirt":
            pygame.draw.rect(yuriH,(120,80,40),(bx_draw,by_draw,s,s))
            pygame.draw.rect(yuriH,(100,65,30),(bx_draw+2,by_draw+2,s-4,s-4))
            for i,(ox,oy) in enumerate([(3,3),(12,8),(5,14),(14,4),(8,12),(2,7),(11,2)]):
                dc=(105+i*3,60+i*2,25+i*2)
                pygame.draw.rect(yuriH,dc,(bx_draw+ox,by_draw+oy,4,3))
            pygame.draw.rect(yuriH,(140,95,50),(bx_draw,by_draw,s,1))
            pygame.draw.rect(yuriH,(140,95,50),(bx_draw,by_draw,1,s))

        elif t=="stone":
            pygame.draw.rect(yuriH,(120,120,120),(bx_draw,by_draw,s,s))
            pygame.draw.rect(yuriH,(105,105,105),(bx_draw+2,by_draw+2,s-4,s-4))
            pygame.draw.line(yuriH,(90,90,90),(bx_draw+3,by_draw+s//2),(bx_draw+s//2-2,by_draw+3))
            pygame.draw.line(yuriH,(90,90,90),(bx_draw+s//2,by_draw+s-4),(bx_draw+s-3,by_draw+s//2+2))
            pygame.draw.line(yuriH,(90,90,90),(bx_draw+4,by_draw+s-4),(bx_draw+s//3,by_draw+s//2+3))
            pygame.draw.rect(yuriH,(145,145,145),(bx_draw,by_draw,s,1))
            pygame.draw.rect(yuriH,(145,145,145),(bx_draw,by_draw,1,s))
            pygame.draw.rect(yuriH,(80,80,80),(bx_draw+s-1,by_draw,1,s))
            pygame.draw.rect(yuriH,(80,80,80),(bx_draw,by_draw+s-1,s,1))

        elif t=="wood":
            pygame.draw.rect(yuriH,(101,67,33),(bx_draw,by_draw,s,s))
            for ring in range(3):
                rc=(101-ring*8,67-ring*5,33-ring*3)
                pygame.draw.rect(yuriH,rc,(bx_draw+ring*3,by_draw+ring*3,s-ring*6,s-ring*6),1)
            for gy in range(0,s,4):
                pygame.draw.line(yuriH,(115,78,40),(bx_draw+1,by_draw+gy),(bx_draw+s-1,by_draw+gy))
            pygame.draw.rect(yuriH,(130,90,50),(bx_draw,by_draw,2,s))
            pygame.draw.rect(yuriH,(75,48,22),(bx_draw+s-2,by_draw,2,s))

        elif t=="leaves":
            pygame.draw.rect(yuriH,(20,100,20),(bx_draw,by_draw,s,s))
            for lx in range(0,s,5):
                for ly in range(0,s,5):
                    if (lx+ly)%10==0:
                        pygame.draw.rect(yuriH,(34,139,34),(bx_draw+lx,by_draw+ly,4,4))
                    else:
                        pygame.draw.rect(yuriH,(15,85,15),(bx_draw+lx,by_draw+ly,3,3))
            pygame.draw.rect(yuriH,(45,155,45),(bx_draw,by_draw,s,1))
            pygame.draw.rect(yuriH,(45,155,45),(bx_draw,by_draw,1,s))

        elif t=="coal":
            pygame.draw.rect(yuriH,(105,105,105),(bx_draw,by_draw,s,s))
            pygame.draw.rect(yuriH,(90,90,90),(bx_draw+2,by_draw+2,s-4,s-4))

            pygame.draw.line(yuriH,(75,75,75),(bx_draw+3,by_draw+s//2),(bx_draw+s//2-2,by_draw+3))
            pygame.draw.line(yuriH,(75,75,75),(bx_draw+s//2,by_draw+s-4),(bx_draw+s-3,by_draw+s//2+2))

            for cx,cy in [(2,2),(9,1),(15,3),(1,8),(7,7),(13,6),(17,9),(2,13),(8,14),(14,12),(17,15),(5,17),(11,16)]:
                if cx+3<s and cy+3<s:
                    pygame.draw.rect(yuriH,(22,22,22),(bx_draw+cx,by_draw+cy,4,3))
                    pygame.draw.rect(yuriH,(15,15,15),(bx_draw+cx+1,by_draw+cy+1,2,1))
            pygame.draw.rect(yuriH,(135,135,135),(bx_draw,by_draw,s,1))
            pygame.draw.rect(yuriH,(135,135,135),(bx_draw,by_draw,1,s))
            pygame.draw.rect(yuriH,(70,70,70),(bx_draw+s-1,by_draw,1,s))
            pygame.draw.rect(yuriH,(70,70,70),(bx_draw,by_draw+s-1,s,1))

        elif t=="iron":
            pygame.draw.rect(yuriH,(105,105,105),(bx_draw,by_draw,s,s))
            pygame.draw.rect(yuriH,(90,90,90),(bx_draw+2,by_draw+2,s-4,s-4))
            pygame.draw.line(yuriH,(75,75,75),(bx_draw+3,by_draw+s//2),(bx_draw+s//2-2,by_draw+3))
            pygame.draw.line(yuriH,(75,75,75),(bx_draw+s//2,by_draw+s-4),(bx_draw+s-3,by_draw+s//2+2))

            for ix,iy in [(2,2),(10,1),(16,3),(1,9),(7,6),(13,5),(17,8),(3,14),(9,13),(15,11),(18,15),(5,18),(12,17)]:
                if ix+4<s and iy+4<s:
                    pygame.draw.rect(yuriH,(175,110,55),(bx_draw+ix,by_draw+iy,4,4))
                    pygame.draw.rect(yuriH,(210,150,80),(bx_draw+ix,by_draw+iy,3,2))
                    pygame.draw.rect(yuriH,(230,175,100),(bx_draw+ix+1,by_draw+iy,1,1))
            pygame.draw.rect(yuriH,(135,135,135),(bx_draw,by_draw,s,1))
            pygame.draw.rect(yuriH,(135,135,135),(bx_draw,by_draw,1,s))
            pygame.draw.rect(yuriH,(70,70,70),(bx_draw+s-1,by_draw,1,s))
            pygame.draw.rect(yuriH,(70,70,70),(bx_draw,by_draw+s-1,s,1))

        elif t=="diamond":
            pygame.draw.rect(yuriH,(105,105,105),(bx_draw,by_draw,s,s))
            pygame.draw.rect(yuriH,(90,90,90),(bx_draw+2,by_draw+2,s-4,s-4))
            pygame.draw.line(yuriH,(75,75,75),(bx_draw+3,by_draw+s//2),(bx_draw+s//2-2,by_draw+3))
            pygame.draw.line(yuriH,(75,75,75),(bx_draw+s//2,by_draw+s-4),(bx_draw+s-3,by_draw+s//2+2))

            for dx,dy in [(2,3),(10,1),(16,4),(1,10),(7,7),(13,6),(18,9),(3,15),(9,13),(15,12),(18,16),(5,18),(12,17)]:
                if dx+4<s and dy+4<s:
                    pygame.draw.rect(yuriH,(0,170,190),(bx_draw+dx,by_draw+dy,4,4))
                    pygame.draw.rect(yuriH,(0,210,230),(bx_draw+dx,by_draw+dy,3,2))
                    pygame.draw.rect(yuriH,(140,255,255),(bx_draw+dx+1,by_draw+dy,2,1))
            pygame.draw.rect(yuriH,(135,135,135),(bx_draw,by_draw,s,1))
            pygame.draw.rect(yuriH,(135,135,135),(bx_draw,by_draw,1,s))
            pygame.draw.rect(yuriH,(70,70,70),(bx_draw+s-1,by_draw,1,s))
            pygame.draw.rect(yuriH,(70,70,70),(bx_draw,by_draw+s-1,s,1))

        elif t=="bedrock":
            pygame.draw.rect(yuriH,(40,40,40),(bx_draw,by_draw,s,s))
            for bpx,bpy,bpw,bph in [(2,2,6,5),(10,1,5,6),(1,10,7,4),(11,9,5,5),(5,5,4,4),(13,13,4,4)]:
                pygame.draw.rect(yuriH,(55,55,55),(bx_draw+bpx,by_draw+bpy,bpw,bph))
            pygame.draw.rect(yuriH,(60,60,60),(bx_draw,by_draw,s,1))
            pygame.draw.rect(yuriH,(25,25,25),(bx_draw+s-1,by_draw,1,s))
            pygame.draw.rect(yuriH,(25,25,25),(bx_draw,by_draw+s-1,s,1))

        elif t=="coal_block":
            pygame.draw.rect(yuriH,(20,20,20),(bx_draw,by_draw,s,s))
            pygame.draw.rect(yuriH,(30,30,30),(bx_draw+2,by_draw+2,s//2-2,s//2-2))
            pygame.draw.rect(yuriH,(30,30,30),(bx_draw+s//2+1,by_draw+2,s//2-3,s//2-2))
            pygame.draw.rect(yuriH,(30,30,30),(bx_draw+2,by_draw+s//2+1,s//2-2,s//2-3))
            pygame.draw.rect(yuriH,(30,30,30),(bx_draw+s//2+1,by_draw+s//2+1,s//2-3,s//2-3))
            pygame.draw.rect(yuriH,(45,45,45),(bx_draw,by_draw,s,1))
            pygame.draw.rect(yuriH,(45,45,45),(bx_draw,by_draw,1,s))

        elif t=="iron_block":
            pygame.draw.rect(yuriH,(180,180,180),(bx_draw,by_draw,s,s))
            pygame.draw.rect(yuriH,(160,160,165),(bx_draw+2,by_draw+2,s//2-2,s//2-2))
            pygame.draw.rect(yuriH,(160,160,165),(bx_draw+s//2+1,by_draw+2,s//2-3,s//2-2))
            pygame.draw.rect(yuriH,(160,160,165),(bx_draw+2,by_draw+s//2+1,s//2-2,s//2-3))
            pygame.draw.rect(yuriH,(160,160,165),(bx_draw+s//2+1,by_draw+s//2+1,s//2-3,s//2-3))
            pygame.draw.rect(yuriH,(210,210,215),(bx_draw,by_draw,s,1))
            pygame.draw.rect(yuriH,(210,210,215),(bx_draw,by_draw,1,s))
            pygame.draw.rect(yuriH,(130,130,135),(bx_draw+s-1,by_draw,1,s))
            pygame.draw.rect(yuriH,(130,130,135),(bx_draw,by_draw+s-1,s,1))

        elif t=="torch":

            t_cx=bx_draw+s//2

            pygame.draw.rect(yuriH,(90,60,20),(t_cx-2,by_draw+s//2,4,s//2-2))

            pygame.draw.rect(yuriH,(255,120,0),(t_cx-3,by_draw+s//4,6,8))
            pygame.draw.rect(yuriH,(255,200,0),(t_cx-2,by_draw+s//4-2,4,6))
            pygame.draw.rect(yuriH,(255,255,180),(t_cx-1,by_draw+s//4-3,2,3))

            flicker_off=1 if (pygame.time.get_ticks()//200)%2==0 else 0
            pygame.draw.rect(yuriH,(255,160,30),(t_cx-2+flicker_off,by_draw+s//4+1,3,4))

        else:
            yuriEH={"dirt":yuriM,"stone":yuriN,"wood":yuriDY,"leaves":yuriDZ,"bedrock":yuriEN,"coal":yuriET,"iron":yuriEU,"coal_block":yuriEV,"iron_block":yuriEW,"diamond":yuriFH}
            pygame.draw.rect(yuriH,yuriEH.get(t,yuriEA),(bx_draw,by_draw,s,s))
            pygame.draw.rect(yuriH,tuple(min(255,c+30) for c in yuriEH.get(t,yuriEA)),(bx_draw,by_draw,s,1))
            pygame.draw.rect(yuriH,tuple(min(255,c+30) for c in yuriEH.get(t,yuriEA)),(bx_draw,by_draw,1,s))
            pygame.draw.rect(yuriH,tuple(max(0,c-30) for c in yuriEH.get(t,yuriEA)),(bx_draw+s-1,by_draw,1,s))
            pygame.draw.rect(yuriH,tuple(max(0,c-30) for c in yuriEH.get(t,yuriEA)),(bx_draw,by_draw+s-1,s,1))

        if t!="torch":
            light=yuriLIGHT.get((x,y),20)
            dark_alpha=255-light
            if dark_alpha>10:
                dark_alpha=((dark_alpha+8)//16)*16
                yuriH.blit(get_dark(min(240,dark_alpha)),(bx_draw,by_draw))

    if not yuriFT:
        surface_y=None
        for sy in range(py-30,py+5):
            if(px,sy)in yuriR:
                surface_y=sy
                break
        if surface_y is not None:
            depth_blocks=max(0,py-surface_y-1)
            sky_dark=min(210,depth_blocks*20)

            if sky_dark>10:
                torch_light=0
                for tx in range(px-7,px+8):
                    for ty in range(py-7,py+8):
                        if yuriR.get((tx,ty))=="torch":
                            dist=max(1,abs(tx-px)+abs(ty-py))
                            torch_light=max(torch_light,220-dist*30)
                sky_dark=max(0,sky_dark-torch_light)
            if sky_dark>10:
                sky_surf=pygame.Surface((yuriA,yuriB),pygame.SRCALPHA)
                sky_surf.fill((0,0,0,sky_dark))
                yuriH.blit(sky_surf,(0,0))

    if not yuriFT and yuriPEEK:
        peek_elapsed=pygame.time.get_ticks()-yuriPEEK_TIMER
        peek_duration=5000
        if peek_elapsed>peek_duration:
            yuriPEEK=False
        else:
            fade=1.0-peek_elapsed/peek_duration
            flicker=0.7+0.3*abs(math.sin(peek_elapsed*0.015))
            alpha=int(210*fade*flicker)
            bg=yuriDIM_BG_COLOR
            dim_surf=pygame.Surface((yuriA,yuriB),pygame.SRCALPHA)
            dim_surf.fill((bg[0],bg[1],bg[2],alpha))
            yuriH.blit(dim_surf,(0,0))
            prism_colors=[(255,0,0),(0,255,0),(0,0,255),(255,255,0),(255,0,255),(0,255,255),(255,128,0),(128,0,255)]
            cell=yuriC//4
            t=pygame.time.get_ticks()
            rng2=random.Random(7)
            for _ in range(20):
                ox=rng2.randint(0,yuriA-yuriC)
                oy=rng2.randint(0,yuriB-yuriC)
                wobble_x=int(4*math.sin(t*0.003+ox))
                wobble_y=int(4*math.cos(t*0.003+oy))
                ore_surf=pygame.Surface((yuriC,yuriC),pygame.SRCALPHA)
                ore_surf.fill((10,0,20,int(230*fade)))
                yuriH.blit(ore_surf,(ox+wobble_x,oy+wobble_y))
                for pi in range(4):
                    for pj in range(4):
                        pc2=prism_colors[(pi*4+pj+(t//200))%len(prism_colors)]
                        s2=pygame.Surface((cell,cell),pygame.SRCALPHA)
                        s2.fill((pc2[0],pc2[1],pc2[2],int(220*fade)))
                        yuriH.blit(s2,(ox+wobble_x+pi*cell,oy+wobble_y+pj*cell))
            for scanline in range(0,yuriB,4):
                sl=pygame.Surface((yuriA,2),pygame.SRCALPHA)
                sl.fill((0,0,0,int(60*fade)))
                yuriH.blit(sl,(0,scanline))
            for p in yuriDIM_PARTICLES[:60]:
                a=max(0,min(255,int(p["alpha"]*fade*flicker)))
                s=pygame.Surface((p["size"],p["size"]),pygame.SRCALPHA)
                s.fill((200,100,255,a))
                yuriH.blit(s,(int(p["x"]),int(p["y"])))

    if yuriFT:
        for en in yuriAO:
            r=en["rect"]
            frozen_surf=pygame.Surface((r.width,r.height),pygame.SRCALPHA)
            frozen_surf.fill((150,0,200,150))
            yuriH.blit(frozen_surf,(r.x-camx,r.y-camy))
        pulse=abs((pygame.time.get_ticks()%1000)-500)/500
        pc=int(80+175*pulse)
        exit_x=yuriFV[0] if yuriFV else 500
        exit_y=(yuriFV[1] if yuriFV else 0)-yuriC*2
        exit_draw=pygame.Rect(exit_x-camx,exit_y-camy,yuriC*2,yuriC*3)
        exit_real=pygame.Rect(exit_x,exit_y,yuriC*2,yuriC*3)
        pygame.draw.rect(yuriH,(pc,0,pc),exit_draw)
        pygame.draw.rect(yuriH,(255,0,255),exit_draw,3)
        if yuriZ.colliderect(exit_real):
            yuriFT=False
            yuriZ.x=yuriDIM_PLAYER_X
            yuriZ.y=yuriDIM_PLAYER_Y
            yuriAA=0
            yuriFU=None
    else:
        if yuriFU:
            pulse=abs((pygame.time.get_ticks()%1000)-500)/500
            pc=int(80+175*pulse)
            portal_draw=pygame.Rect(yuriFU["rect"].x-camx,yuriFU["rect"].y-camy,yuriC*2,yuriC*3)
            pygame.draw.rect(yuriH,(pc,0,pc),portal_draw)
            pygame.draw.rect(yuriH,(255,0,255),portal_draw,3)

    if yuriFF=="time_gear":
        prism_cols=[(255,0,0),(255,128,0),(255,255,0),(0,255,0),(0,255,255),(0,0,255),(180,0,255)]
        player_col=prism_cols[(pygame.time.get_ticks()//80)%len(prism_cols)]
    elif yuriFF:
        gear_colors={"helmet":yuriEU,"diamond_helmet":yuriFH,"wood_gear":yuriFO,"stone_gear":yuriFS,"coal_gear":yuriFP,"iron_gear":yuriFQ,"diamond_gear":yuriFR,"portal_key":yuriFW,"time_prism":yuriFX}
        player_col=gear_colors.get(yuriFF,yuriO)
    else:
        player_col=yuriO
    pygame.draw.rect(yuriH,player_col,(yuriZ.x-camx,yuriZ.y-camy,yuriZ.width,yuriZ.height))

    name_surf=yuriJ.render(yuriW,True,(255,255,255))
    name_bg=pygame.Surface((name_surf.get_width()+6,name_surf.get_height()+2))
    name_bg.set_alpha(150)
    name_bg.fill((0,0,0))
    name_x=yuriZ.x-camx+yuriZ.width//2-name_surf.get_width()//2
    name_y=yuriZ.y-camy-25
    yuriH.blit(name_bg,(name_x-3,name_y-1))
    yuriH.blit(name_surf,(name_x,name_y))
    for en in yuriAO:
        r=en["rect"]
        pygame.draw.rect(yuriH,yuriP,(r.x-camx,r.y-camy,r.width,r.height))

    for i in range(yuriEB):
        r=yuriEC[i]
        yuriH.blit(yuriDX_inv[i],r.topleft)
        if i==yuriEE:pygame.draw.rect(yuriH,(255,255,0),r,3)
        if yuriED[i]:
            if yuriED[i]=="sword":
                pygame.draw.rect(yuriH,(200,200,200),(r.x+10,r.y+10,30,30))
                pygame.draw.polygon(yuriH,(150,150,150),[(r.x+15,r.y+35),(r.x+35,r.y+15),(r.x+25,r.y+15),(r.x+25,r.y+10),(r.x+20,r.y+10),(r.x+15,r.y+25)])
            else:
                item_name=yuriED[i] if isinstance(yuriED[i],str) else yuriED[i]
                yuriEL={"grass":yuriL,"dirt":yuriM,"stone":yuriN,"wood":yuriDY,"leaves":yuriDZ,"bedrock":yuriEN,"tnt":yuriEO,"coal":yuriET,"iron":yuriEU,"coal_block":yuriEV,"iron_block":yuriEW,"helmet":yuriEU,"diamond":yuriFH,"diamond_helmet":yuriFH,"wood_gear":yuriFO,"stone_gear":yuriFS,"coal_gear":yuriFP,"iron_gear":yuriFQ,"diamond_gear":yuriFR,"portal_key":yuriFW,"time_prism":yuriFX,"time_gear":yuriFX,"time_collapse":yuriFW,"prism_shatterer":(200,100,255),"torch":(255,160,30)}
                pygame.draw.rect(yuriH,yuriEL.get(item_name,(100,100,100)),(r.x+5,r.y+5,40,30))
                if item_name!="sword":
                    yuriEJ=yuriJ.render(f"{yuriAK.get(item_name,0)}",True,(255,255,255))
                    yuriEM=pygame.Surface((yuriEJ.get_width()+4,yuriEJ.get_height()+2))
                    yuriEM.fill((0,0,0))
                    yuriEM.blit(yuriEJ,(2,1))
                    yuriH.blit(yuriEM,(r.x+5,r.y+30))

    hud_x=10
    hud_y=10
    pygame.draw.rect(yuriH,(60,0,0),(hud_x,hud_y,204,20))
    pygame.draw.rect(yuriH,(220,0,0),(hud_x+2,hud_y+2,int(200*max(0,yuriAF)/max(1,yuriAE)),16))
    pygame.draw.rect(yuriH,(255,255,255),(hud_x,hud_y,204,20),2)
    hp_txt=yuriJ.render(f"HP {int(yuriAF)}/{yuriAE}",True,(255,255,255))
    yuriH.blit(hp_txt,(hud_x+4,hud_y+2))
    pygame.draw.rect(yuriH,(0,0,60),(hud_x,hud_y+26,204,14))
    xp_needed=yuriAG(yuriAC)
    pygame.draw.rect(yuriH,(0,120,255),(hud_x+2,hud_y+28,int(200*min(1,yuriAD/max(1,xp_needed))),10))
    pygame.draw.rect(yuriH,(255,255,255),(hud_x,hud_y+26,204,14),2)
    lv_txt=yuriJ.render(f"LV {yuriAC}",True,(255,255,255))
    yuriH.blit(lv_txt,(hud_x+4,hud_y+44))

    if yuriEP:
        overlay=pygame.Surface((yuriA,yuriB))
        overlay.set_alpha(180)
        overlay.fill((0,0,0))
        yuriH.blit(overlay,(0,0))
        grid_x=yuriA//2-90
        grid_y=yuriB//2-90
        for r in range(3):
            for c in range(3):
                cell=pygame.Rect(grid_x+c*60,grid_y+r*60,55,55)
                pygame.draw.rect(yuriH,(100,100,100),cell)
                pygame.draw.rect(yuriH,(255,255,255),cell,2)
                if yuriEQ[r][c]:
                    yuriEL={"grass":yuriL,"dirt":yuriM,"stone":yuriN,"wood":yuriDY,"leaves":yuriDZ,"bedrock":yuriEN,"coal":yuriET,"iron":yuriEU,"coal_block":yuriEV,"iron_block":yuriEW,"diamond":yuriFH}
                    pygame.draw.rect(yuriH,yuriEL.get(yuriEQ[r][c],(100,100,100)),(cell.x+5,cell.y+5,45,45))
        craft_btn=pygame.Rect(yuriA//2-50,yuriB//2+100,100,40)
        pygame.draw.rect(yuriH,(0,200,0),craft_btn)
        pygame.draw.rect(yuriH,(255,255,255),craft_btn,2)
        yuriH.blit(yuriJ.render("CRAFT",True,(255,255,255)),(craft_btn.x+20,craft_btn.y+10))

    for tnt in yuriER:
        elapsed=(pygame.time.get_ticks()-tnt["time"])/1000
        size=int(30+elapsed*5)
        flash=int(elapsed*4)%2==0
        col=(255,200,0)if flash else(255,100,0)
        pygame.draw.rect(yuriH,col,(tnt["x"]-camx,tnt["y"]-camy,size,size))

    if yuriEZ or len(yuriFB)>0:
        current_time=pygame.time.get_ticks()
        yuriFB=[m for m in yuriFB if current_time-m["time"]<yuriFC]
        chat_y=yuriB-150
        visible_msgs=[m for m in yuriFB[-5:]]
        for i,msg_obj in enumerate(visible_msgs):
            age=current_time-msg_obj["time"]
            alpha=255
            if age>yuriFC-1000:
                alpha=int(255*(yuriFC-age)/1000)
            chat_bg=pygame.Surface((500,25))
            chat_bg.set_alpha(min(150,alpha))
            chat_bg.fill((0,0,0))
            yuriH.blit(chat_bg,(10,chat_y+i*27))
            msg_surf=yuriJ.render(msg_obj["msg"],True,(255,255,255))
            msg_surf.set_alpha(alpha)
            yuriH.blit(msg_surf,(15,chat_y+i*27+3))

    if yuriEZ:
        input_bg=pygame.Surface((yuriA-20,35))
        input_bg.set_alpha(200)
        input_bg.fill((0,0,0))
        yuriH.blit(input_bg,(10,yuriB-40))
        pygame.draw.rect(yuriH,(255,255,255),(10,yuriB-40,yuriA-20,35),2)
        prompt=yuriJ.render(f"> {yuriFA}{'_' if pygame.time.get_ticks()%1000<500 else ' '}",True,(255,255,255))
        yuriH.blit(prompt,(15,yuriB-35))

    if yuriFD:
        overlay=pygame.Surface((yuriA,yuriB))
        overlay.set_alpha(180)
        overlay.fill((0,0,0))
        yuriH.blit(overlay,(0,0))
        inv_x=yuriA//2-270
        inv_y=yuriB//2-150
        title=yuriJ.render("Inventory",True,(255,255,255))
        yuriH.blit(title,(inv_x,inv_y-30))
        for r in range(4):
            for c in range(9):
                cell=pygame.Rect(inv_x+c*60,inv_y+r*60,55,55)
                pygame.draw.rect(yuriH,(80,80,80),cell)
                pygame.draw.rect(yuriH,(200,200,200),cell,2)
                if yuriFE[r][c]:
                    if isinstance(yuriFE[r][c],dict):
                        item_name=yuriFE[r][c]["item"]
                        item_count=yuriFE[r][c]["count"]
                    else:
                        item_name=yuriFE[r][c]
                        item_count=1
                        yuriFE[r][c]={"item":item_name,"count":1}
                    yuriEL={"grass":yuriL,"dirt":yuriM,"stone":yuriN,"wood":yuriDY,"leaves":yuriDZ,"bedrock":yuriEN,"tnt":yuriEO,"coal":yuriET,"iron":yuriEU,"coal_block":yuriEV,"iron_block":yuriEW,"helmet":yuriEU,"diamond":yuriFH,"diamond_helmet":yuriFH,"wood_gear":yuriFO,"stone_gear":yuriFS,"coal_gear":yuriFP,"iron_gear":yuriFQ,"diamond_gear":yuriFR,"portal_key":yuriFW,"time_prism":yuriFX,"time_gear":yuriFX,"time_collapse":yuriFW,"prism_shatterer":(200,100,255),"torch":(255,160,30)}
                    pygame.draw.rect(yuriH,yuriEL.get(item_name,(100,100,100)),(cell.x+5,cell.y+5,45,30))
                    count_txt=yuriJ.render(str(item_count),True,(255,255,255))
                    yuriH.blit(count_txt,(cell.x+5,cell.y+35))
        hb_title=yuriJ.render("Hotbar",True,(255,255,255))
        yuriH.blit(hb_title,(inv_x,inv_y+250))
        for i in range(9):
            hb=pygame.Rect(inv_x+i*60,inv_y+260,55,55)
            pygame.draw.rect(yuriH,(60,60,60),hb)
            pygame.draw.rect(yuriH,(255,255,0)if i==yuriEE else(200,200,200),hb,2)
            if yuriED[i]:
                if yuriED[i]=="sword":
                    pygame.draw.rect(yuriH,(200,200,200),(hb.x+10,hb.y+10,35,35))
                else:
                    yuriEL={"grass":yuriL,"dirt":yuriM,"stone":yuriN,"wood":yuriDY,"leaves":yuriDZ,"bedrock":yuriEN,"tnt":yuriEO,"coal":yuriET,"iron":yuriEU,"coal_block":yuriEV,"iron_block":yuriEW,"helmet":yuriEU}
                    pygame.draw.rect(yuriH,yuriEL.get(yuriED[i],(100,100,100)),(hb.x+5,hb.y+5,45,30))
                    if yuriED[i]!="sword":
                        count_txt=yuriJ.render(str(yuriAK.get(yuriED[i],0)),True,(255,255,255))
                        yuriH.blit(count_txt,(hb.x+5,hb.y+35))
        armor_title=yuriJ.render("Gear Set",True,(255,255,255))
        yuriH.blit(armor_title,(inv_x-80,inv_y+30))
        armor=pygame.Rect(inv_x-80,inv_y+60,55,55)
        pygame.draw.rect(yuriH,(80,80,80),armor)
        pygame.draw.rect(yuriH,(200,200,200),armor,2)
        if yuriFF:
            gear_colors={"helmet":yuriEU,"diamond_helmet":yuriFH,"wood_gear":yuriFO,"stone_gear":yuriFS,"coal_gear":yuriFP,"iron_gear":yuriFQ,"diamond_gear":yuriFR,"portal_key":yuriFW,"time_prism":yuriFX,"time_gear":yuriFX,"time_collapse":yuriFW,"prism_shatterer":(200,100,255),"torch":(255,160,30)}
            pygame.draw.rect(yuriH,gear_colors.get(yuriFF,yuriEU),(armor.x+5,armor.y+5,45,45))
        if yuriFG:
            mx,my=pygame.mouse.get_pos()
            item_name=yuriFG["item"] if isinstance(yuriFG,dict) else yuriFG
            yuriEL={"grass":yuriL,"dirt":yuriM,"stone":yuriN,"wood":yuriDY,"leaves":yuriDZ,"bedrock":yuriEN,"tnt":yuriEO,"coal":yuriET,"iron":yuriEU,"coal_block":yuriEV,"iron_block":yuriEW,"helmet":yuriEU,"sword":(200,200,200),"diamond":yuriFH,"diamond_helmet":yuriFH,"wood_gear":yuriFO,"stone_gear":yuriFS,"coal_gear":yuriFP,"iron_gear":yuriFQ,"diamond_gear":yuriFR,"portal_key":yuriFW,"time_prism":yuriFX,"time_gear":yuriFX,"time_collapse":yuriFW,"prism_shatterer":(200,100,255),"torch":(255,160,30)}
            pygame.draw.rect(yuriH,yuriEL.get(item_name,(100,100,100)),(mx-20,my-20,40,40))
            if isinstance(yuriFG,dict):
                count_txt=yuriJ.render(str(yuriFG["count"]),True,(255,255,255))
                yuriH.blit(count_txt,(mx-15,my+15))

    pygame.display.flip()
    yuriI.tick(60)