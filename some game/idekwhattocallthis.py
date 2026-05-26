
import pygame
import sys
import random
import os
import json
import math
import socket
import threading
import time
from collections import deque

pygame.init()

if not os.path.exists("worlds"):
    os.makedirs("worlds")

# ── Display ──────────────────────────────────────────────────────────────────
yuriA,yuriB=900,500
yuriC=40
yuriD=0.6
yuriE=-12
yuriF=5
yuriG=120
yuriEK=False

yuriH=pygame.display.set_mode((yuriA,yuriB))
pygame.display.set_caption("Sandbox Game")
yuriI=pygame.time.Clock()
yuriJ=pygame.font.SysFont(None,24)

# ── Colours ──────────────────────────────────────────────────────────────────
yuriK=(135,206,235)
yuriL=(60,180,75)
yuriM=(120,80,40)
yuriN=(120,120,120)
yuriO=(0,120,255)
yuriP=(0,200,0)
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
yuriPEEK=False
yuriPEEK_TIMER=0

ITEM_COLORS={
    "grass":yuriL,"dirt":yuriM,"stone":yuriN,"wood":yuriDY,"leaves":yuriDZ,
    "bedrock":yuriEN,"tnt":yuriEO,"coal":yuriET,"iron":yuriEU,
    "coal_block":yuriEV,"iron_block":yuriEW,"helmet":yuriEU,
    "diamond":yuriFH,"diamond_helmet":yuriFH,
    "wood_gear":yuriFO,"stone_gear":yuriFS,"coal_gear":yuriFP,
    "iron_gear":yuriFQ,"diamond_gear":yuriFR,
    "portal_key":yuriFW,"time_prism":yuriFX,"time_gear":yuriFX,
    "time_collapse":yuriFW,"prism_shatterer":(200,100,255),
    "torch":(255,160,30),"sword":(200,200,200),
}

PLAYER_COLORS=[
    (0,120,255),(255,80,0),(0,200,80),(255,200,0),
    (200,0,200),(0,220,220),(255,120,120),(120,255,120),
]

# ── World state ───────────────────────────────────────────────────────────────
WORLD_SEED=0
yuriR={}       # overworld blocks
yuriS=set()    # generated overworld columns
yuriT=set()    # loaded overworld chunks
yuriU=16       # chunk width

yuriDIM_BLOCKS={}
yuriDIM_GEN=set()
yuriDIM_PLAYER_X=500
yuriDIM_PLAYER_Y=0
yuriDIM_PARTICLES=[]
yuriDIM_FLASH_TIME=0
yuriDIM_BG_COLOR=(15,0,30)

# ── Player state ──────────────────────────────────────────────────────────────
yuriV=None          # save name
yuriW="Player"      # player name
yuriX=""            # name input buffer
yuriFK=False        # name box focused

yuriY=[200,100]
yuriZ=pygame.Rect(*yuriY,30,40)
yuriAA=0.0          # vy
yuriAB=False        # on_ground

yuriAC=1            # level
yuriAD=0            # xp
yuriAE=10           # max_health
yuriAF=yuriAE       # health

yuriEP=False        # crafting open
yuriEQ=[[None]*3 for _ in range(3)]
yuriER=[]           # live TNT list
yuriEX=False        # helmet equipped bool
yuriEY=0
yuriFI=False
yuriFJ=0
yuriFM=0            # gear tier
yuriFN={0:["grass","dirt","leaves","wood","torch"],1:["stone"],2:["coal"],3:["iron"],4:["diamond"],
        5:["grass","dirt","leaves","wood","stone","coal","iron","diamond","time_prism","torch"],
        6:["grass","dirt","leaves","wood","stone","coal","iron","diamond","time_prism","torch"]}
yuriEZ=False        # chat open
yuriFA=""           # chat input
yuriFB=[]           # chat messages
yuriFC=5000
yuriFD=False        # inventory open
yuriFE=[[None]*9 for _ in range(4)]
yuriFF=None         # equipped gear
yuriFG=None         # held item in inventory
yuriFT=False        # in dimension
yuriFU=None         # portal rect
yuriFV=[]           # dim exit pos

yuriAO=[]           # enemies (server only / host only)
yuriAP=30
yuriAEILE=0.1

yuriAK={"grass":0,"dirt":0,"stone":0,"wood":0,"leaves":0,"bedrock":0,"tnt":0,"coal":0,
        "iron":0,"coal_block":0,"iron_block":0,"helmet":0,"diamond":0,"diamond_helmet":0,
        "wood_gear":0,"stone_gear":0,"coal_gear":0,"iron_gear":0,"diamond_gear":0,
        "portal_key":0,"time_prism":0,"time_gear":0,"time_collapse":0,
        "prism_shatterer":0,"torch":0}
yuriAL=list(yuriAK.keys())
yuriEB=9
yuriEC=[pygame.Rect(10+i*60,yuriB-60,50,50) for i in range(yuriEB)]
yuriED=["sword"]+[None]*8
yuriEE=0

yuriDX_inv=[pygame.Surface((d.width,d.height),pygame.SRCALPHA) for d in yuriEC]
for _s in yuriDX_inv:_s.fill((255,255,255,80))

# ── Multiplayer state ──────────────────────────────────────────────────────────
NET_MODE=None           # None / "host" / "client"
NET_PORT=25565
NET_SERVER_SOCK=None    # host: listening socket
NET_CLIENTS={}          # host: {client_id: {"sock","addr","name","x","y","buf":""}}
NET_CLIENT_SOCK=None    # client: connection to host
NET_CLIENT_BUF=""       # client recv buffer
NET_MY_ID=None          # client: our id assigned by host
NET_REMOTE_PLAYERS={}   # everyone: {id:{"name","x","y","color_idx"}}
NET_HOST_IP=""          # shown in chat
NET_NEXT_ID=1           # host: next client id to assign
NET_LOCK=threading.Lock()

def net_get_local_ip():
    try:
        s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
        s.connect(("8.8.8.8",80))
        ip=s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

def net_send(sock,msg_dict):
    """Send a newline-delimited JSON message."""
    try:
        data=json.dumps(msg_dict)+"\n"
        sock.sendall(data.encode())
        return True
    except:
        return False

def net_parse_buf(buf):
    """Split buffer into complete messages and remainder."""
    msgs=[]
    while "\n" in buf:
        line,buf=buf.split("\n",1)
        line=line.strip()
        if line:
            try:msgs.append(json.loads(line))
            except:pass
    return msgs,buf

# ── Host: accept thread ──────────────────────────────────────────────────────
def host_accept_loop():
    global NET_NEXT_ID
    NET_SERVER_SOCK.settimeout(1.0)
    while NET_MODE=="host":
        try:
            conn,addr=NET_SERVER_SOCK.accept()
        except socket.timeout:
            continue
        except:
            break
        with NET_LOCK:
            cid=NET_NEXT_ID;NET_NEXT_ID+=1
            NET_CLIENTS[cid]={"sock":conn,"addr":addr,"name":"?","x":200,"y":100,"buf":"","color_idx":cid%len(PLAYER_COLORS)}
        t=threading.Thread(target=host_client_loop,args=(cid,),daemon=True)
        t.start()

def host_client_loop(cid):
    """Per-client receive loop on host."""
    global NET_CLIENTS,NET_REMOTE_PLAYERS
    sock=NET_CLIENTS[cid]["sock"]
    sock.settimeout(2.0)
    with NET_LOCK:
        blocks_payload={f"{x},{y}":t for(x,y),t in yuriR.items()}
        welcome={
            "type":"welcome",
            "id":cid,
            "seed":WORLD_SEED,
            "blocks":blocks_payload,
            "color_idx":NET_CLIENTS[cid]["color_idx"],
        }
    net_send(sock,welcome)

    buf=""
    while NET_MODE=="host":
        try:
            chunk=sock.recv(4096).decode(errors="ignore")
        except socket.timeout:
            continue
        except:
            break
        if not chunk:break
        buf+=chunk
        msgs,buf=net_parse_buf(buf)
        for msg in msgs:
            host_handle(cid,msg)

    with NET_LOCK:
        name=NET_CLIENTS[cid]["name"]
        del NET_CLIENTS[cid]
        if cid in NET_REMOTE_PLAYERS:del NET_REMOTE_PLAYERS[cid]
    push_chat(f"{name} left the game.")
    host_broadcast({"type":"player_leave","id":cid},exclude=None)

def host_handle(cid,msg):
    """Process a message from a client, called from client thread."""
    global NET_REMOTE_PLAYERS,yuriR,yuriS
    t=msg.get("type")
    with NET_LOCK:
        if cid not in NET_CLIENTS:return
        cl=NET_CLIENTS[cid]

    if t=="hello":
        name=msg.get("name","Player")[:15]
        with NET_LOCK:
            NET_CLIENTS[cid]["name"]=name
            NET_REMOTE_PLAYERS[cid]={"name":name,"x":200,"y":100,"color_idx":NET_CLIENTS[cid]["color_idx"]}
        push_chat(f"{name} joined the game.")
        host_broadcast({"type":"player_join","id":cid,"name":name,"color_idx":NET_CLIENTS[cid]["color_idx"]},exclude=None)
        existing={}
        with NET_LOCK:
            for oid,oc in NET_CLIENTS.items():
                if oid!=cid:existing[oid]={"name":oc["name"],"x":oc["x"],"y":oc["y"],"color_idx":oc["color_idx"]}
        existing[0]={"name":yuriW,"x":yuriZ.x,"y":yuriZ.y,"color_idx":0}
        net_send(cl["sock"],{"type":"all_players","players":existing})

    elif t=="move":
        x,y=msg.get("x",200),msg.get("y",100)
        with NET_LOCK:
            NET_CLIENTS[cid]["x"]=x
            NET_CLIENTS[cid]["y"]=y
            if cid in NET_REMOTE_PLAYERS:
                NET_REMOTE_PLAYERS[cid]["x"]=x
                NET_REMOTE_PLAYERS[cid]["y"]=y
        host_broadcast({"type":"move","id":cid,"x":x,"y":y},exclude=cid)

    elif t=="block_break":
        bx,by=msg.get("bx",0),msg.get("by",0)
        with NET_LOCK:
            if(bx,by) in yuriR and yuriR[(bx,by)]!="bedrock":
                del yuriR[(bx,by)]
        host_broadcast({"type":"block_break","bx":bx,"by":by},exclude=cid)

    elif t=="block_place":
        bx,by,bt=msg.get("bx",0),msg.get("by",0),msg.get("bt","stone")
        with NET_LOCK:
            yuriR[(bx,by)]=bt
        host_broadcast({"type":"block_place","bx":bx,"by":by,"bt":bt},exclude=cid)

    elif t=="chat":
        name=NET_CLIENTS[cid]["name"]
        text=msg.get("text","")[:80]
        full=f"<{name}> {text}"
        push_chat(full)
        host_broadcast({"type":"chat","msg":full},exclude=None)

    elif t=="chunk_req":
        ch=msg.get("chunk",0)
        with NET_LOCK:
            for col in range(ch*yuriU,ch*yuriU+yuriU):
                if col not in yuriS:
                    _gen_col_seeded(col)
            chunk_blocks={f"{x},{y}":bt for(x,y),bt in yuriR.items()
                          if yuriBO(x)==ch}
        net_send(NET_CLIENTS[cid]["sock"],{"type":"chunk_data","chunk":ch,"blocks":chunk_blocks})

def host_broadcast(msg,exclude):
    with NET_LOCK:
        targets=list(NET_CLIENTS.items())
    for cid,cl in targets:
        if cid==exclude:continue
        net_send(cl["sock"],msg)

def push_chat(text):
    """Thread-safe chat push (used by host threads)."""
    with NET_LOCK:
        yuriFB.append({"msg":text,"time":pygame.time.get_ticks()})
        if len(yuriFB)>10:yuriFB.pop(0)

# ── Client recv thread ────────────────────────────────────────────────────────
def client_recv_loop():
    global NET_CLIENT_BUF,NET_CLIENT_SOCK
    NET_CLIENT_SOCK.settimeout(2.0)
    buf=""
    while NET_MODE=="client":
        try:
            chunk=NET_CLIENT_SOCK.recv(8192).decode(errors="ignore")
        except socket.timeout:
            continue
        except:
            break
        if not chunk:break
        buf+=chunk
        msgs,buf=net_parse_buf(buf)
        for msg in msgs:
            CLIENT_INBOX.append(msg)

CLIENT_INBOX=[]

def client_handle(msg):
    """Process server messages on the main thread (safe to touch game state)."""
    global NET_MY_ID,NET_REMOTE_PLAYERS,yuriR,yuriS,WORLD_SEED
    t=msg.get("type")

    if t=="welcome":
        NET_MY_ID=msg["id"]
        WORLD_SEED=msg["seed"]
        for k,bt in msg.get("blocks",{}).items():
            x,y=map(int,k.split(","))
            yuriR[(x,y)]=bt
            yuriS.add(x)
        color_idx=msg.get("color_idx",1)
        NET_REMOTE_PLAYERS[0]={"name":yuriW,"x":0,"y":0,"color_idx":color_idx}
        net_send(NET_CLIENT_SOCK,{"type":"hello","name":yuriW})

    elif t=="all_players":
        for pid_s,pd in msg.get("players",{}).items():
            pid=int(pid_s)
            NET_REMOTE_PLAYERS[pid]=pd

    elif t=="player_join":
        pid=msg["id"]
        NET_REMOTE_PLAYERS[pid]={"name":msg["name"],"x":200,"y":100,"color_idx":msg.get("color_idx",1)}
        yuriFB.append({"msg":f"{msg['name']} joined the game.","time":pygame.time.get_ticks()})

    elif t=="player_leave":
        pid=msg["id"]
        if pid in NET_REMOTE_PLAYERS:del NET_REMOTE_PLAYERS[pid]

    elif t=="move":
        pid=msg["id"]
        if pid in NET_REMOTE_PLAYERS:
            NET_REMOTE_PLAYERS[pid]["x"]=msg["x"]
            NET_REMOTE_PLAYERS[pid]["y"]=msg["y"]

    elif t=="block_break":
        bx,by=msg["bx"],msg["by"]
        if(bx,by) in yuriR:del yuriR[(bx,by)]

    elif t=="block_place":
        bx,by,bt=msg["bx"],msg["by"],msg["bt"]
        yuriR[(bx,by)]=bt

    elif t=="chat":
        yuriFB.append({"msg":msg["msg"],"time":pygame.time.get_ticks()})
        if len(yuriFB)>10:yuriFB.pop(0)

    elif t=="chunk_data":
        for k,bt in msg.get("blocks",{}).items():
            x,y=map(int,k.split(","))
            yuriR[(x,y)]=bt
            yuriS.add(x)

# ── Seeded world gen ──────────────────────────────────────────────────────────
def _rng_for_col(col):
    return random.Random(WORLD_SEED^(col*2654435761)&0xFFFFFFFF)

def _gen_tree(rng,col,h):
    tree_h=rng.randint(4,7)
    for ty in range(h-tree_h,h):yuriR[(col,ty)]="wood"
    for lx in range(col-2,col+3):
        for ly in range(h-tree_h-2,h-tree_h+1):
            if abs(lx-col)<=2 and not(lx==col and ly>=h-tree_h):
                yuriR[(lx,ly)]="leaves"

def _gen_col_seeded(col):
    if col in yuriS:return
    yuriS.add(col)
    rng=_rng_for_col(col)
    h=8+rng.randint(-1,1)
    yuriR[(col,h)]="grass"
    for y in range(h+1,h+4):yuriR[(col,y)]="dirt"
    for y in range(h+4,50):
        if y>35 and rng.random()<0.01:yuriR[(col,y)]="diamond"
        elif rng.random()<0.05:yuriR[(col,y)]="coal"
        elif rng.random()<0.03:yuriR[(col,y)]="iron"
        else:yuriR[(col,y)]="stone"
    for y in range(50,53):yuriR[(col,y)]="bedrock"
    if rng.random()<0.15:_gen_tree(rng,col,h)
    if rng.random()<yuriAEILE:
        spawn_y=h*yuriC-yuriAP
        yuriAO.append({"rect":pygame.Rect(col*yuriC,spawn_y,yuriAP,yuriAP),"health":10,"chunk":col})

def yuriDIM_GEN_COL(col):
    if col in yuriDIM_GEN:return
    yuriDIM_GEN.add(col)
    chunk=col//yuriU
    rng=random.Random(WORLD_SEED^(chunk*9999+col*31))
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
            for ty in range(h-rng.randint(3,6),h):yuriDIM_BLOCKS[(col,ty)]="wood"
    elif period==3:
        for y in range(5,50):
            if rng.random()<0.4:yuriDIM_BLOCKS[(col,y)]="stone"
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

def yuriBO(x):return x//yuriU

def _load_chunk(ch):
    if ch in yuriT:return
    yuriT.add(ch)
    if NET_MODE=="client":
        net_send(NET_CLIENT_SOCK,{"type":"chunk_req","chunk":ch})
    else:
        for col in range(ch*yuriU,ch*yuriU+yuriU):
            _gen_col_seeded(col)

def _unload_chunks(cur):
    old=[c for c in yuriT if abs(c-cur)>3]
    for c in old:
        yuriT.remove(c)
        yuriAO[:]=[e for e in yuriAO if e.get("chunk")!=c]

def yuriNEARBLOCKS():
    active=yuriDIM_BLOCKS if yuriFT else yuriR
    px=yuriZ.centerx//yuriC;py=yuriZ.centery//yuriC
    for x in range(px-2,px+3):
        for y in range(py-3,py+4):
            if(x,y) in active and active[(x,y)]!="torch":yield(x,y)

# ── Save / Load ───────────────────────────────────────────────────────────────
def yuriBZ(n):return f"worlds/{n}.json"

def yuriCB():
    if not yuriV:return
    data={
        "blocks":{f"{x},{y}":t for(x,y),t in yuriR.items()},
        "seed":WORLD_SEED,
        "player":[yuriZ.x,yuriZ.y],
        "inventory":yuriAK,"level":yuriAC,"xp":yuriAD,
        "health":yuriAF,"max_health":yuriAE,"player_name":yuriW,
        "enemies":[{"x":e["rect"].x,"y":e["rect"].y,"health":e["health"],"chunk":e.get("chunk")} for e in yuriAO],
        "hotbar":yuriED,"helmet_equipped":yuriEX,"armor_slot":yuriFF,"gear_tier":yuriFM,
    }
    with open(yuriBZ(yuriV),"w") as f:json.dump(data,f)

def yuriCE(n):
    global yuriR,yuriS,yuriZ,yuriAK,yuriAC,yuriAD,yuriAF,yuriAE,yuriW,yuriT,yuriV
    global yuriAO,yuriED,yuriEX,yuriEY,yuriFF,yuriFI,yuriFJ,yuriX,yuriFM,WORLD_SEED
    p=yuriBZ(n)
    if not os.path.exists(p):return
    with open(p) as f:data=json.load(f)
    blocks={tuple(map(int,k.split(","))):v for k,v in data["blocks"].items()}
    yuriR.update(blocks)
    yuriS=set(x for x,_ in blocks)
    WORLD_SEED=data.get("seed",random.randint(0,999999))
    yuriZ.x,yuriZ.y=data["player"]
    yuriAK=data["inventory"]
    for item in yuriAL:
        if item not in yuriAK:yuriAK[item]=0
    yuriAC=data["level"];yuriAD=data["xp"]
    yuriAF=data["health"];yuriAE=data["max_health"]
    yuriW=data.get("player_name","Player");yuriX=yuriW
    yuriED=data.get("hotbar",[None]*yuriEB)
    yuriEX=data.get("helmet_equipped",False)
    yuriFF=data.get("armor_slot",None)
    yuriFM={"wood_gear":1,"stone_gear":2,"coal_gear":3,"iron_gear":4,"diamond_gear":5,"time_gear":6}.get(yuriFF,0)
    if yuriFF=="time_gear" and yuriAE<110:yuriAE=110
    yuriFI=yuriFF in("diamond_helmet","iron_gear")
    yuriEY=5 if yuriEX else 0;yuriFJ=10 if yuriFI else 0
    yuriV=n;yuriAO=[]
    for e in data.get("enemies",[]):
        yuriAO.append({"rect":pygame.Rect(e["x"],e["y"],yuriAP,yuriAP),"health":e["health"],"chunk":e.get("chunk")})

def list_saves():
    if not os.path.exists("worlds"):return[]
    return sorted(f[:-5] for f in os.listdir("worlds") if f.endswith(".json"))

def delete_save(name):
    p=yuriBZ(name)
    if os.path.exists(p):os.remove(p)

# ── Crafting ──────────────────────────────────────────────────────────────────
def yuriAG(x):return 10+x*5

def yuriES():
    p=[[yuriEQ[r][c] for c in range(3)] for r in range(3)]
    if(p[0][0]=="dirt" and p[0][2]=="dirt" and p[1][1]=="dirt" and p[2][0]=="dirt" and p[2][2]=="dirt" and
       p[0][1]=="stone" and p[1][0]=="stone" and p[1][2]=="stone" and p[2][1]=="stone"):return "tnt"
    if all(p[r][c]=="coal" for r in range(3) for c in range(3)):return "coal_block"
    if all(p[r][c]=="iron" for r in range(3) for c in range(3)):return "iron_block"
    def gear_shape(m):
        return(p[0][0]==m and p[0][1]==m and p[0][2]==m and
               p[1][0]==m and p[1][2]==m and p[2][0]==m and p[2][2]==m and
               p[1][1] is None and p[2][1] is None)
    for mat,res in[("iron","iron_gear"),("diamond","diamond_gear"),("wood","wood_gear"),("stone","stone_gear"),("coal","coal_gear")]:
        if gear_shape(mat):return res
    def helmet_shape(m):
        return(p[0][0]==m and p[0][1]==m and p[0][2]==m and
               p[1][0]==m and p[1][2]==m and p[1][1] is None and
               p[2][0] is None and p[2][1] is None and p[2][2] is None)
    if helmet_shape("iron"):return "helmet"
    if helmet_shape("diamond"):return "diamond_helmet"
    if(p[0][0]=="diamond" and p[0][2]=="diamond" and p[1][1]=="diamond" and
       p[2][0]=="diamond" and p[2][2]=="diamond" and
       p[0][1] is None and p[1][0] is None and p[1][2] is None and p[2][1] is None):return "prism_shatterer"
    if(p[1][1]=="prism_shatterer" and
       p[0][0]=="diamond" and p[0][1]=="diamond" and p[0][2]=="diamond" and
       p[1][0]=="diamond" and p[1][2]=="diamond" and
       p[2][0]=="diamond" and p[2][1]=="diamond" and p[2][2]=="diamond"):return "portal_key"
    if(p[0][0]=="time_prism" and p[0][2]=="time_prism" and p[1][1]=="time_prism" and
       p[2][0]=="time_prism" and p[2][2]=="time_prism" and
       p[0][1] is None and p[1][0] is None and p[1][2] is None and p[2][1] is None):return "time_collapse"
    if(p[0][0]=="time_prism" and p[0][1]=="time_prism" and p[0][2]=="time_prism" and
       p[1][0]=="time_prism" and p[1][2]=="time_prism" and p[2][0]=="time_prism" and p[2][2]=="time_prism" and
       p[1][1] is None and p[2][1] is None):return "time_gear"
    if(p[0][1]=="coal" and p[1][1]=="wood" and
       all(p[r][c] is None for r,c in[(0,0),(0,2),(1,0),(1,2),(2,0),(2,1),(2,2)])):return "torch"
    return None

# ── Menu state ────────────────────────────────────────────────────────────────
yuriCM="menu"
yuriLASTSAVE=0
MENU_STATE="main"
MENU_SAVES=[]
MENU_SCROLL=0
MENU_NEW_NAME=""
MENU_DELETE_CONFIRM=""
MENU_ACTION=""
MENU_JOIN_IP=""
MENU_JOIN_TYPING=False
MENU_JOIN_STATUS=""

def menu_enter_save_select(action):
    global MENU_STATE,MENU_SAVES,MENU_SCROLL,MENU_ACTION,MENU_DELETE_CONFIRM
    MENU_ACTION=action;MENU_SAVES=list_saves();MENU_SCROLL=0;MENU_DELETE_CONFIRM="";MENU_STATE="save_select"

def menu_start_new():
    global MENU_STATE,MENU_NEW_NAME
    MENU_NEW_NAME="";MENU_STATE="new_name"

def start_lan_host():
    global NET_MODE,NET_SERVER_SOCK,NET_HOST_IP,NET_REMOTE_PLAYERS
    try:
        NET_SERVER_SOCK=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        NET_SERVER_SOCK.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
        NET_SERVER_SOCK.bind(("",NET_PORT))
        NET_SERVER_SOCK.listen(8)
        NET_MODE="host"
        NET_HOST_IP=net_get_local_ip()
        NET_REMOTE_PLAYERS[0]={"name":yuriW,"x":yuriZ.x,"y":yuriZ.y,"color_idx":0}
        t=threading.Thread(target=host_accept_loop,daemon=True)
        t.start()
        return True
    except Exception as ex:
        return False

def stop_lan():
    global NET_MODE,NET_SERVER_SOCK,NET_CLIENT_SOCK,NET_CLIENTS,NET_REMOTE_PLAYERS,NET_MY_ID
    NET_MODE=None
    try:
        if NET_SERVER_SOCK:NET_SERVER_SOCK.close()
    except:pass
    NET_SERVER_SOCK=None
    try:
        if NET_CLIENT_SOCK:NET_CLIENT_SOCK.close()
    except:pass
    NET_CLIENT_SOCK=None
    with NET_LOCK:
        NET_CLIENTS.clear()
        NET_REMOTE_PLAYERS.clear()
    NET_MY_ID=None

# ── Position broadcast timer ──────────────────────────────────────────────────
NET_LAST_POS_SEND=0
NET_POS_INTERVAL=50   # ms

# ── Main loop ─────────────────────────────────────────────────────────────────
_dark_cache={}
def get_dark(alpha):
    if alpha not in _dark_cache:
        s2=pygame.Surface((yuriC,yuriC),pygame.SRCALPHA);s2.fill((0,0,0,alpha));_dark_cache[alpha]=s2
    return _dark_cache[alpha]

dx=0

while True:
    now_ms=pygame.time.get_ticks()
    camx=yuriZ.centerx-yuriA//2
    camy=yuriZ.centery-yuriB//2

    # ── Process client inbox ─────────────────────────────────────────────────
    if NET_MODE=="client":
        while CLIENT_INBOX:
            client_handle(CLIENT_INBOX.pop(0))

    # ── Broadcast our position ───────────────────────────────────────────────
    if NET_MODE in("host","client") and now_ms-NET_LAST_POS_SEND>NET_POS_INTERVAL:
        NET_LAST_POS_SEND=now_ms
        pmsg={"type":"move","x":yuriZ.x,"y":yuriZ.y}
        if NET_MODE=="host":
            with NET_LOCK:
                NET_REMOTE_PLAYERS[0]["x"]=yuriZ.x
                NET_REMOTE_PLAYERS[0]["y"]=yuriZ.y
            host_broadcast({"type":"move","id":0,"x":yuriZ.x,"y":yuriZ.y},exclude=None)
        else:
            if NET_CLIENT_SOCK:net_send(NET_CLIENT_SOCK,pmsg)

    # ═══════════════════════════════════════════════════════════════════════════
    # BUG FIX 1: Event loop is now INSIDE the while True loop (was unindented)
    # ═══════════════════════════════════════════════════════════════════════════
    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            yuriCB();stop_lan();pygame.quit();sys.exit()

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
            for _s in yuriDX_inv:_s.fill((255,255,255,80))

        # ── MENU EVENTS ──────────────────────────────────────────────────────
        # BUG FIX 2: Menu event block is now INSIDE the event loop (was unindented)
        if yuriCM=="menu":
            if MENU_STATE=="main":
                if e.type==pygame.MOUSEBUTTONDOWN:
                    mx,my=pygame.mouse.get_pos()
                    tb=pygame.Rect(yuriA//2-150,245,300,40)
                    if tb.collidepoint(mx,my):yuriFK=True
                    else:yuriFK=False
                    new_btn=pygame.Rect(yuriA//2-170,320,110,36)
                    load_btn=pygame.Rect(yuriA//2-50,320,110,36)
                    join_btn=pygame.Rect(yuriA//2+70,320,110,36)
                    if new_btn.collidepoint(mx,my):menu_start_new()
                    elif load_btn.collidepoint(mx,my):menu_enter_save_select("load")
                    elif join_btn.collidepoint(mx,my):
                        MENU_JOIN_TYPING=True
                        MENU_STATE="join"

                if e.type==pygame.KEYDOWN:
                    if yuriFK:
                        if e.key==pygame.K_BACKSPACE:yuriX=yuriX[:-1]
                        elif e.key==pygame.K_RETURN:yuriFK=False
                        elif e.unicode.isprintable() and len(yuriX)<15:yuriX+=e.unicode
                    else:
                        if e.key==pygame.K_n:menu_start_new()
                        elif e.key==pygame.K_l:menu_enter_save_select("load")
                        elif e.key==pygame.K_j:
                            MENU_JOIN_TYPING=True
                            MENU_STATE="join"

            elif MENU_STATE=="new_name":
                if e.type==pygame.KEYDOWN:
                    if e.key==pygame.K_ESCAPE:MENU_STATE="main"
                    elif e.key==pygame.K_RETURN:
                        raw=MENU_NEW_NAME.strip()
                        save_name=raw if raw else "world"
                        base=save_name;idx=2
                        while os.path.exists(yuriBZ(save_name)):
                            save_name=f"{base}_{idx}";idx+=1
                        yuriW=yuriX.strip() if yuriX.strip() else "Player"
                        WORLD_SEED=random.randint(0,999999)
                        yuriR.clear();yuriS.clear();yuriT.clear();yuriAO.clear()
                        yuriV=save_name;yuriCB();yuriCM="game"
                    elif e.key==pygame.K_BACKSPACE:MENU_NEW_NAME=MENU_NEW_NAME[:-1]
                    elif e.unicode.isprintable() and len(MENU_NEW_NAME)<20:
                        if e.unicode not in r'\/:*?"<>|':MENU_NEW_NAME+=e.unicode

            elif MENU_STATE=="save_select":
                if e.type==pygame.KEYDOWN:
                    if e.key==pygame.K_ESCAPE:MENU_STATE="main"
                if e.type==pygame.MOUSEBUTTONDOWN:
                    mx,my=pygame.mouse.get_pos()
                    back_btn=pygame.Rect(yuriA//2-60,yuriB-60,120,36)
                    if back_btn.collidepoint(mx,my):MENU_STATE="main"
                    if e.button==4:MENU_SCROLL=max(0,MENU_SCROLL-1)
                    if e.button==5:MENU_SCROLL=min(max(0,len(MENU_SAVES)-5),MENU_SCROLL+1)
                    list_x=yuriA//2-200;list_y=160
                    for i,sname in enumerate(MENU_SAVES[MENU_SCROLL:MENU_SCROLL+5]):
                        row=pygame.Rect(list_x,list_y+i*60,400,50)
                        del_btn=pygame.Rect(list_x+310,list_y+i*60+10,80,30)
                        if del_btn.collidepoint(mx,my):
                            if MENU_DELETE_CONFIRM==sname:
                                delete_save(sname);MENU_SAVES=list_saves()
                                MENU_SCROLL=min(MENU_SCROLL,max(0,len(MENU_SAVES)-5));MENU_DELETE_CONFIRM=""
                            else:MENU_DELETE_CONFIRM=sname
                        elif row.collidepoint(mx,my):
                            yuriW=yuriX.strip() if yuriX.strip() else "Player"
                            yuriR.clear();yuriS.clear();yuriT.clear();yuriAO.clear()
                            yuriCE(sname);yuriCM="game"

            elif MENU_STATE=="join":
                if e.type==pygame.KEYDOWN:
                    if e.key==pygame.K_ESCAPE:
                        MENU_STATE="main"
                        MENU_JOIN_STATUS=""
                    elif e.key==pygame.K_BACKSPACE:
                        MENU_JOIN_IP=MENU_JOIN_IP[:-1]
                    elif e.key==pygame.K_RETURN:
                        MENU_JOIN_STATUS="Connecting..."
                        yuriW=yuriX.strip() if yuriX.strip() else "Player"
                        try:
                            sock=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
                            sock.settimeout(5)
                            sock.connect((MENU_JOIN_IP.strip(),NET_PORT))
                            sock.settimeout(None)
                            NET_CLIENT_SOCK=sock
                            NET_MODE="client"
                            t=threading.Thread(target=client_recv_loop,daemon=True)
                            t.start()
                            yuriR.clear();yuriS.clear();yuriT.clear();yuriAO.clear()
                            yuriV=None
                            yuriCM="game"
                            MENU_JOIN_STATUS=""
                            MENU_STATE="main"
                        except Exception as ex:
                            MENU_JOIN_STATUS=f"Failed: {ex}"
                    elif e.unicode.isprintable() and len(MENU_JOIN_IP)<39:
                        MENU_JOIN_IP+=e.unicode

        # ── GAME EVENTS ──────────────────────────────────────────────────────
        # BUG FIX 3: Game events are now a sibling elif of "if yuriCM==menu",
        #            NOT nested inside the "join" menu state.
        elif yuriCM=="game":
            if e.type==pygame.KEYDOWN:
                if yuriEZ:
                    if e.key==pygame.K_RETURN:
                        if yuriFA.strip():
                            if yuriFA.startswith("/"):
                                parts=yuriFA.split()
                                cmd=parts[0]
                                if cmd=="/lan" and NET_MODE is None:
                                    if start_lan_host():
                                        yuriFB.append({"msg":f"LAN open  IP: {NET_HOST_IP}  Port: {NET_PORT}","time":now_ms})
                                        yuriFB.append({"msg":f"World seed: {WORLD_SEED}","time":now_ms})
                                    else:
                                        yuriFB.append({"msg":"Failed to open LAN (port busy?)","time":now_ms})
                                elif cmd=="/lan" and NET_MODE=="host":
                                    yuriFB.append({"msg":f"LAN already open  IP: {NET_HOST_IP}:{NET_PORT}","time":now_ms})
                                elif cmd=="/stophost" and NET_MODE=="host":
                                    stop_lan()
                                    yuriFB.append({"msg":"LAN closed.","time":now_ms})
                                elif cmd=="/tp" and len(parts)==3:
                                    try:
                                        tx,ty=int(parts[1]),int(parts[2])
                                        yuriZ.x,yuriZ.y=tx,ty;yuriAA=0
                                        yuriFB.append({"msg":f"Teleported to ({tx},{ty})","time":now_ms})
                                    except:yuriFB.append({"msg":"Error: /tp x y","time":now_ms})
                                elif cmd=="/give" and len(parts)>=2:
                                    item=parts[1];amount=int(parts[2]) if len(parts)>2 else 1
                                    if item in yuriAK:
                                        yuriAK[item]+=amount
                                        if item not in yuriED and None in yuriED:yuriED[yuriED.index(None)]=item
                                        yuriFB.append({"msg":f"Gave {amount}x {item}","time":now_ms})
                                    else:yuriFB.append({"msg":f"Unknown item '{item}'","time":now_ms})
                                else:
                                    yuriFB.append({"msg":"Unknown command","time":now_ms})
                            else:
                                full=f"<{yuriW}> {yuriFA}"
                                yuriFB.append({"msg":full,"time":now_ms})
                                if NET_MODE=="host":
                                    host_broadcast({"type":"chat","msg":full},exclude=None)
                                elif NET_MODE=="client":
                                    net_send(NET_CLIENT_SOCK,{"type":"chat","text":yuriFA})
                            if len(yuriFB)>10:yuriFB.pop(0)
                        yuriFA="";yuriEZ=False
                    elif e.key==pygame.K_ESCAPE:yuriFA="";yuriEZ=False
                    elif e.key==pygame.K_BACKSPACE:yuriFA=yuriFA[:-1]
                    elif e.unicode.isprintable() and len(yuriFA)<50:yuriFA+=e.unicode
                else:
                    if e.key==pygame.K_t:yuriEZ=True
                    elif e.key==pygame.K_i:
                        yuriFD=not yuriFD
                        if yuriFD:
                            for r in range(4):
                                for c in range(9):yuriFE[r][c]=None
                            slot_idx=0
                            for item,count in yuriAK.items():
                                if yuriFF and item==yuriFF:continue
                                if count>0 and item not in yuriED and item!="sword":
                                    remaining=count
                                    while remaining>0 and slot_idx<36:
                                        r=slot_idx//9;c=slot_idx%9
                                        yuriFE[r][c]={"item":item,"count":min(remaining,64)}
                                        remaining-=min(remaining,64);slot_idx+=1
                        else:
                            items_in_grid=set()
                            for r in range(4):
                                for c in range(9):
                                    if yuriFE[r][c] and isinstance(yuriFE[r][c],dict):items_in_grid.add(yuriFE[r][c]["item"])
                            for item in items_in_grid:yuriAK[item]=0
                            for r in range(4):
                                for c in range(9):
                                    if yuriFE[r][c] and isinstance(yuriFE[r][c],dict):yuriAK[yuriFE[r][c]["item"]]+=yuriFE[r][c]["count"]
                            yuriFG=None
                    elif e.key==pygame.K_e:
                        yuriEP=not yuriEP
                        if not yuriEP:
                            for r in range(3):
                                for c in range(3):
                                    if yuriEQ[r][c]:yuriAK[yuriEQ[r][c]]+=1;yuriEQ[r][c]=None
                    elif e.key==pygame.K_SPACE and yuriAB:yuriAA=yuriE
                    elif e.key==pygame.K_1:yuriEE=0
                    elif e.key==pygame.K_2:yuriEE=1
                    elif e.key in[pygame.K_3,pygame.K_4,pygame.K_5,pygame.K_6,pygame.K_7,pygame.K_8,pygame.K_9,pygame.K_0]:
                        yuriEE=[pygame.K_3,pygame.K_4,pygame.K_5,pygame.K_6,pygame.K_7,pygame.K_8,pygame.K_9,pygame.K_0].index(e.key)+2

            if e.type==pygame.MOUSEBUTTONDOWN and not yuriEZ:
                mx,my=pygame.mouse.get_pos()
                bx,by=(mx+camx)//yuriC,(my+camy)//yuriC

                # BUG FIX 4: Inventory click handling — removed stray `continue`
                # that was preventing block break/place from ever running.
                # Now inventory clicks are handled first, then we fall through
                # to crafting/block logic only if inventory is closed.
                if yuriFD:
                    inv_x=yuriA//2-270;inv_y=yuriB//2-150
                    for r in range(4):
                        for c in range(9):
                            cell=pygame.Rect(inv_x+c*60,inv_y+r*60,55,55)
                            if cell.collidepoint(mx,my):
                                if e.button==1:
                                    if isinstance(yuriFE[r][c],str):yuriFE[r][c]={"item":yuriFE[r][c],"count":1}
                                    if yuriFG is None:yuriFG=yuriFE[r][c];yuriFE[r][c]=None
                                    elif yuriFE[r][c] is None:yuriFE[r][c]=yuriFG;yuriFG=None
                                    elif isinstance(yuriFG,dict) and isinstance(yuriFE[r][c],dict) and yuriFE[r][c]["item"]==yuriFG["item"]:
                                        total=yuriFE[r][c]["count"]+yuriFG["count"]
                                        if total<=64:yuriFE[r][c]["count"]=total;yuriFG=None
                                        else:yuriFE[r][c]["count"]=64;yuriFG["count"]=total-64
                                    else:yuriFE[r][c],yuriFG=yuriFG,yuriFE[r][c]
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
                                        item_name=yuriED[i];count=yuriAK.get(item_name,0)
                                        if count>0:yuriFG={"item":item_name,"count":count};yuriAK[item_name]=0;yuriED[i]=None
                                    elif yuriED[i]=="sword":yuriFG="sword";yuriED[i]=None
                                else:
                                    if isinstance(yuriFG,dict):
                                        if yuriED[i] is None or yuriED[i]=="sword":
                                            yuriED[i]=yuriFG["item"];yuriAK[yuriFG["item"]]+=yuriFG["count"];yuriFG=None
                                        else:
                                            old_name=yuriED[i];old_count=yuriAK.get(old_name,0)
                                            yuriED[i]=yuriFG["item"];yuriAK[yuriFG["item"]]+=yuriFG["count"]
                                            yuriFG={"item":old_name,"count":old_count} if old_count>0 else None
                                            if old_count>0:yuriAK[old_name]=0
                                    elif yuriFG=="sword":
                                        if yuriED[i]:yuriED[i],yuriFG="sword",yuriED[i]
                                        else:yuriED[i]="sword";yuriFG=None
                                    else:yuriED[i],yuriFG=yuriFG,yuriED[i]
                    armor=pygame.Rect(inv_x-80,inv_y+60,55,55)
                    if armor.collidepoint(mx,my) and e.button==1:
                        if yuriFG is None:
                            if yuriFF:
                                yuriFG=yuriFF;old_gear=yuriFF;old_tier=yuriFM;yuriFF=None;yuriFM=0
                                if old_tier==1:yuriEX=False;yuriAE-=5;yuriAF=min(yuriAF,yuriAE)
                                elif old_tier==2:yuriFI=False;yuriAE-=10;yuriAF=min(yuriAF,yuriAE)
                                elif old_gear=="diamond_gear":yuriAE-=15;yuriAF=min(yuriAF,yuriAE)
                                elif old_gear=="time_gear":yuriAE-=100;yuriAF=min(yuriAF,yuriAE)
                        else:
                            held_item=yuriFG["item"] if isinstance(yuriFG,dict) else yuriFG
                            if held_item in["helmet","diamond_helmet","wood_gear","stone_gear","coal_gear","iron_gear","diamond_gear","time_gear"]:
                                if yuriFF:
                                    old_gear=yuriFF;old_tier=yuriFM;yuriFF=held_item
                                    yuriFG=old_gear
                                    new_tier={"wood_gear":1,"stone_gear":2,"coal_gear":3,"iron_gear":4,"diamond_gear":5,"time_gear":6}.get(held_item,0)
                                    yuriFM=new_tier
                                    if old_gear in["helmet","wood_gear","stone_gear","coal_gear"]:yuriEX=False;yuriAE-=5;yuriAF=min(yuriAF,yuriAE)
                                    elif old_gear in["diamond_helmet","iron_gear"]:yuriFI=False;yuriAE-=10;yuriAF=min(yuriAF,yuriAE)
                                    elif old_gear=="diamond_gear":yuriAE-=15;yuriAF=min(yuriAF,yuriAE)
                                    elif old_gear=="time_gear":yuriAE-=100;yuriAF=min(yuriAF,yuriAE)
                                    if held_item in["helmet","wood_gear","stone_gear","coal_gear"]:yuriEX=True;yuriAE+=5;yuriAF+=5
                                    elif held_item in["diamond_helmet","iron_gear"]:yuriFI=True;yuriAE+=10;yuriAF+=10
                                    elif held_item=="diamond_gear":yuriAE+=15;yuriAF+=15
                                    elif held_item=="time_gear":yuriAE+=100;yuriAF+=100
                                else:
                                    yuriFF=held_item
                                    yuriFG=None if not(isinstance(yuriFG,dict) and yuriFG["count"]>1) else {"item":held_item,"count":yuriFG["count"]-1}
                                    yuriFM={"wood_gear":1,"stone_gear":2,"coal_gear":3,"iron_gear":4,"diamond_gear":5,"time_gear":6}.get(held_item,0)
                                    if held_item in["helmet","wood_gear","stone_gear","coal_gear"]:yuriEX=True;yuriAE+=5;yuriAF+=5
                                    elif held_item in["diamond_helmet","iron_gear"]:yuriFI=True;yuriAE+=10;yuriAF+=10
                                    elif held_item=="diamond_gear":yuriAE+=15;yuriAF+=15
                                    elif held_item=="time_gear":yuriAE+=100;yuriAF+=100

                # BUG FIX 5: Crafting and block interaction now in an `elif`
                # so they only run when inventory is CLOSED (not after a `continue`)
                elif yuriEP:
                    grid_x=yuriA//2-90;grid_y=yuriB//2-90
                    NO_CRAFT={"sword","tnt","helmet","diamond_helmet","coal_block","iron_block","wood_gear","stone_gear","coal_gear","iron_gear","diamond_gear","portal_key"}
                    for r in range(3):
                        for c in range(3):
                            cell_rect=pygame.Rect(grid_x+c*60,grid_y+r*60,55,55)
                            if cell_rect.collidepoint(mx,my):
                                if e.button==1 and yuriED[yuriEE] and yuriED[yuriEE] not in NO_CRAFT:
                                    if yuriAK.get(yuriED[yuriEE],0)>0:
                                        if yuriEQ[r][c]:yuriAK[yuriEQ[r][c]]+=1
                                        yuriEQ[r][c]=yuriED[yuriEE];yuriAK[yuriED[yuriEE]]-=1
                                        if yuriAK[yuriED[yuriEE]]<=0:yuriED[yuriEE]=None
                                elif e.button==3 and yuriEQ[r][c]:yuriAK[yuriEQ[r][c]]+=1;yuriEQ[r][c]=None
                    craft_btn=pygame.Rect(yuriA//2-50,yuriB//2+100,100,40)
                    if craft_btn.collidepoint(mx,my):
                        result=yuriES()
                        if result:
                            for r in range(3):
                                for c in range(3):yuriEQ[r][c]=None
                            yuriAK[result]+=6 if result=="torch" else 1
                            if result not in yuriED and None in yuriED:yuriED[yuriED.index(None)]=result

                else:
                    # sword attack
                    if e.button==1 and yuriED[yuriEE]=="sword":
                        for en in yuriAO[:]:
                            if((yuriZ.centerx-en["rect"].centerx)**2+(yuriZ.centery-en["rect"].centery)**2)**0.5<120:
                                en["health"]-=5
                                if en["health"]<=0:
                                    yuriAO.remove(en);yuriAD+=5
                                    while yuriAD>=yuriAG(yuriAC):yuriAD-=yuriAG(yuriAC);yuriAC+=1;yuriAE+=2;yuriAF=yuriAE

                    # block break
                    if e.button==1 and yuriED[yuriEE] not in{"tnt","helmet","diamond_helmet"}:
                        active_b=yuriDIM_BLOCKS if yuriFT else yuriR
                        if(bx,by) in active_b and active_b[(bx,by)]!="bedrock":
                            block_type=active_b[(bx,by)]
                            held_tier={"wood_gear":1,"stone_gear":2,"coal_gear":3,"iron_gear":4,"diamond_gear":5,"time_gear":6}.get(yuriED[yuriEE],0)
                            effective_tier=max(yuriFM,held_tier)
                            can_break=block_type=="time_prism"
                            if not can_break:
                                for tier in range(effective_tier+1):
                                    if block_type in yuriFN.get(tier,[]):can_break=True;break
                            if can_break:
                                t2=active_b[(bx,by)]
                                yuriAK[t2]=yuriAK.get(t2,0)+1;del active_b[(bx,by)]
                                if t2 not in yuriED and None in yuriED:yuriED[yuriED.index(None)]=t2
                                if not yuriFT:
                                    if NET_MODE=="host":host_broadcast({"type":"block_break","bx":bx,"by":by},exclude=None)
                                    elif NET_MODE=="client":net_send(NET_CLIENT_SOCK,{"type":"block_break","bx":bx,"by":by})

                    # block place
                    NO_PLACE={"tnt","helmet","diamond_helmet","coal_block","iron_block","wood_gear","stone_gear","coal_gear","iron_gear","diamond_gear","portal_key","prism_shatterer","time_collapse"}
                    if e.button==3 and yuriED[yuriEE] and yuriED[yuriEE]!="sword":
                        cur_item=yuriED[yuriEE]
                        if cur_item=="time_collapse" and yuriAK.get("time_collapse",0)>0 and yuriFT and not yuriDIM_COLLAPSE:
                            yuriDIM_COLLAPSE=True
                            yuriDIM_COLLAPSE_TIMER=now_ms
                            yuriAK["time_collapse"]-=1
                            if yuriAK["time_collapse"]<=0:yuriED[yuriEE]=None
                        elif cur_item=="prism_shatterer" and yuriAK.get("prism_shatterer",0)>0 and not yuriFT:
                            yuriPEEK=True;yuriPEEK_TIMER=now_ms
                        elif cur_item=="portal_key" and yuriAK.get("portal_key",0)>0 and not yuriFT:
                            px_block=(yuriZ.right//yuriC)+1;py_block=yuriZ.bottom//yuriC
                            portal_rect=pygame.Rect(px_block*yuriC,(py_block-3)*yuriC,yuriC*2,yuriC*3)
                            yuriFU={"x":px_block*yuriC,"y":(py_block-3)*yuriC,"rect":portal_rect}
                            yuriAK["portal_key"]-=1
                            if yuriAK["portal_key"]<=0:yuriED[yuriEE]=None
                        elif cur_item=="tnt" and yuriAK.get("tnt",0)>0 and not yuriFT and(bx,by)not in yuriR:
                            yuriER.append({"x":bx*yuriC,"y":by*yuriC,"time":now_ms})
                            yuriAK["tnt"]-=1
                            if yuriAK["tnt"]<=0:yuriED[yuriEE]=None
                        elif cur_item not in NO_PLACE and yuriAK.get(cur_item,0)>0 and(bx,by)not in(yuriDIM_BLOCKS if yuriFT else yuriR):
                            active_place=yuriDIM_BLOCKS if yuriFT else yuriR
                            active_place[(bx,by)]=cur_item;yuriAK[cur_item]-=1
                            if yuriAK[cur_item]<=0:yuriED[yuriEE]=None
                            if not yuriFT:
                                if NET_MODE=="host":host_broadcast({"type":"block_place","bx":bx,"by":by,"bt":cur_item},exclude=None)
                                elif NET_MODE=="client":net_send(NET_CLIENT_SOCK,{"type":"block_place","bx":bx,"by":by,"bt":cur_item})

    # ── MENU DRAW ─────────────────────────────────────────────────────────────
    if yuriCM=="menu":
        yuriH.fill((20,20,20))
        if MENU_STATE=="main":
            yuriH.blit(yuriJ.render("Sandbox Game",True,(255,255,255)),(yuriA//2-80,150))
            yuriH.blit(yuriJ.render("Your Name:",True,(200,200,200)),(yuriA//2-150,210))
            tb=pygame.Rect(yuriA//2-150,235,300,40)
            pygame.draw.rect(yuriH,(60,60,60),tb)
            pygame.draw.rect(yuriH,(255,255,0)if yuriFK else(150,150,150),tb,3 if yuriFK else 2)
            disp=yuriX if yuriX else"Click to type..."
            col_t=(255,255,255)if yuriX else(128,128,128)
            nr=yuriJ.render(disp,True,col_t);yuriH.blit(nr,(tb.x+10,tb.y+10))
            if yuriFK and now_ms%1000<500:cx=tb.x+10+nr.get_width();pygame.draw.line(yuriH,(255,255,255),(cx,tb.y+8),(cx,tb.y+32),2)
            for lbl,rect,col_b in[
                ("New World",pygame.Rect(yuriA//2-170,310,110,36),(0,150,0)),
                ("Load World",pygame.Rect(yuriA//2-50,310,110,36),(0,80,180)),
                ("Join LAN",pygame.Rect(yuriA//2+70,310,110,36),(120,0,160)),
            ]:
                pygame.draw.rect(yuriH,col_b,rect)
                pygame.draw.rect(yuriH,(255,255,255),rect,2)
                yuriH.blit(yuriJ.render(lbl,True,(255,255,255)),(rect.x+8,rect.y+8))
            yuriH.blit(yuriJ.render("N=New  L=Load  J=Join LAN",True,(100,100,100)),(yuriA//2-115,360))

        elif MENU_STATE=="new_name":
            yuriH.blit(yuriJ.render("New World — Save Name:",True,(255,255,255)),(yuriA//2-130,200))
            box=pygame.Rect(yuriA//2-150,235,300,40)
            pygame.draw.rect(yuriH,(60,60,60),box);pygame.draw.rect(yuriH,(255,255,0),box,3)
            txt=yuriJ.render(MENU_NEW_NAME if MENU_NEW_NAME else"world",True,(255,255,255)if MENU_NEW_NAME else(128,128,128))
            yuriH.blit(txt,(box.x+10,box.y+10))
            if now_ms%1000<500:cx=box.x+10+txt.get_width();pygame.draw.line(yuriH,(255,255,255),(cx,box.y+8),(cx,box.y+32),2)
            yuriH.blit(yuriJ.render("Enter=confirm   Esc=back",True,(160,160,160)),(yuriA//2-115,295))

        elif MENU_STATE=="save_select":
            yuriH.blit(yuriJ.render("Load World:",True,(255,255,255)),(yuriA//2-60,120))
            list_x=yuriA//2-200;list_y=160
            if not MENU_SAVES:
                yuriH.blit(yuriJ.render("No saves found.",True,(180,180,180)),(yuriA//2-70,200))
            else:
                for i,sname in enumerate(MENU_SAVES[MENU_SCROLL:MENU_SCROLL+5]):
                    row=pygame.Rect(list_x,list_y+i*60,400,50)
                    pygame.draw.rect(yuriH,(50,50,80),row);pygame.draw.rect(yuriH,(150,150,255),row,2)
                    yuriH.blit(yuriJ.render(sname,True,(255,255,255)),(list_x+10,list_y+i*60+14))
                    del_btn=pygame.Rect(list_x+310,list_y+i*60+10,80,30)
                    pygame.draw.rect(yuriH,(200,0,0)if MENU_DELETE_CONFIRM==sname else(120,0,0),del_btn)
                    pygame.draw.rect(yuriH,(255,100,100),del_btn,2)
                    yuriH.blit(yuriJ.render("Sure?"if MENU_DELETE_CONFIRM==sname else"Delete",True,(255,255,255)),(del_btn.x+6,del_btn.y+6))
                if len(MENU_SAVES)>5:yuriH.blit(yuriJ.render(f"Scroll ({MENU_SCROLL+1}-{min(MENU_SCROLL+5,len(MENU_SAVES))} of {len(MENU_SAVES)})",True,(150,150,150)),(list_x,list_y+310))
            back_btn=pygame.Rect(yuriA//2-60,yuriB-60,120,36)
            pygame.draw.rect(yuriH,(80,80,80),back_btn);pygame.draw.rect(yuriH,(200,200,200),back_btn,2)
            yuriH.blit(yuriJ.render("Back",True,(255,255,255)),(back_btn.x+38,back_btn.y+8))

        elif MENU_STATE=="join":
            yuriH.blit(yuriJ.render("Join LAN — Enter host IP:",True,(255,255,255)),(yuriA//2-145,200))
            box=pygame.Rect(yuriA//2-150,235,300,40)
            pygame.draw.rect(yuriH,(60,60,60),box);pygame.draw.rect(yuriH,(255,255,0),box,3)
            txt=yuriJ.render(MENU_JOIN_IP if MENU_JOIN_IP else"192.168.x.x",True,(255,255,255)if MENU_JOIN_IP else(100,100,100))
            yuriH.blit(txt,(box.x+10,box.y+10))
            if now_ms%1000<500:cx=box.x+10+txt.get_width();pygame.draw.line(yuriH,(255,255,255),(cx,box.y+8),(cx,box.y+32),2)
            yuriH.blit(yuriJ.render("Enter=connect   Esc=back",True,(160,160,160)),(yuriA//2-115,295))
            if MENU_JOIN_STATUS:yuriH.blit(yuriJ.render(MENU_JOIN_STATUS,True,(255,200,100)),(yuriA//2-150,330))
            yuriH.blit(yuriJ.render(f"Port: {NET_PORT}",True,(100,100,100)),(yuriA//2-35,360))

        pygame.display.flip();yuriI.tick(60);continue

    # ════════════════════════ GAME LOGIC ═════════════════════════════════════
    for tnt in yuriER[:]:
        if now_ms-tnt["time"]>3000:
            yuriER.remove(tnt)
            tx,ty=tnt["x"]//yuriC,tnt["y"]//yuriC
            for ex2 in range(tx-3,tx+4):
                for ey2 in range(ty-3,ty+4):
                    if((ex2-tx)**2+(ey2-ty)**2)**0.5<=3.5 and(ex2,ey2) in yuriR and yuriR[(ex2,ey2)]!="bedrock":
                        yuriAK[yuriR[(ex2,ey2)]]=yuriAK.get(yuriR[(ex2,ey2)],0)+1;del yuriR[(ex2,ey2)]

    cur=yuriBO(yuriZ.centerx//yuriC)
    if yuriFT:
        for c in range(cur-2,cur+3):
            for col in range(c*yuriU,c*yuriU+yuriU):yuriDIM_GEN_COL(col)
    else:
        for c in range(cur-2,cur+3):_load_chunk(c)
        _unload_chunks(cur)

    if NET_MODE!="client" and not yuriFT and now_ms-yuriLASTSAVE>30000:
        yuriCB();yuriLASTSAVE=now_ms

    # ── Lighting ──────────────────────────────────────────────────────────────
    px=yuriZ.centerx//yuriC;py=yuriZ.centery//yuriC
    visible=[]
    active_blocks=yuriDIM_BLOCKS if yuriFT else yuriR
    RW,RH=22,17
    for x in range(px-RW,px+RW):
        for y in range(py-RH,py+RH):
            if(x,y) in active_blocks:visible.append((x,y,active_blocks[(x,y)]))

    yuriLIGHT={}
    FALLOFF=38
    queue=deque()
    light_map={}
    for x in range(px-RW,px+RW):
        for y in range(py-RH,py+RH):
            if(x,y) not in active_blocks:
                if light_map.get((x,y),0)<255:light_map[(x,y)]=255;queue.append((x,y,255))

    for x in range(px-RW,px+RW):
        for y in range(py-RH,py+RH):
            if active_blocks.get((x,y))=="torch":
                yuriLIGHT[(x,y)]=220
                for nx,ny in((x,y-1),(x-1,y),(x+1,y),(x,y+1)):
                    if(nx,ny) not in active_blocks:
                        if light_map.get((nx,ny),0)<220:light_map[(nx,ny)]=220;queue.append((nx,ny,220))

    while queue:
        cx2,cy2,cl=queue.popleft()
        for nx,ny in((cx2,cy2+1),(cx2-1,cy2),(cx2+1,cy2),(cx2,cy2-1)):
            if abs(nx-px)>RW+2 or abs(ny-py)>RH+2:continue
            nl=cl-FALLOFF
            if nl<=20:continue
            if(nx,ny) not in active_blocks:
                if light_map.get((nx,ny),0)<nl:light_map[(nx,ny)]=nl;queue.append((nx,ny,nl))
            else:
                fl=nl-10
                if yuriLIGHT.get((nx,ny),0)<fl:yuriLIGHT[(nx,ny)]=fl

    for x in range(px-RW,px+RW):
        depth=0;blocked=False
        for y in range(py-RH,py+RH):
            if(x,y) in active_blocks:
                if not blocked:
                    if yuriLIGHT.get((x,y),0)<240:yuriLIGHT[(x,y)]=240
                    blocked=True
                else:
                    depth+=1;fb=max(20,240-depth*30)
                    if yuriLIGHT.get((x,y),0)<fb:yuriLIGHT[(x,y)]=fb

    # ── Movement ──────────────────────────────────────────────────────────────
    # BUG FIX 6: `keys` is now fetched once and reused for both the horizontal
    # movement block and the jump check, avoiding NameError when chat/inv open.
    keys=pygame.key.get_pressed()
    dx=0
    if not yuriEZ and not yuriFD:
        dx=(-yuriF if keys[pygame.K_a]else 0)+(yuriF if keys[pygame.K_d]else 0)
        yuriZ.x+=dx

    for x,y in yuriNEARBLOCKS():
        r=pygame.Rect(x*yuriC,y*yuriC,yuriC,yuriC)
        if yuriZ.colliderect(r):
            if dx<0:yuriZ.left=r.right
            if dx>0:yuriZ.right=r.left

    yuriAA+=yuriD;yuriZ.y+=yuriAA
    yuriAB=False
    for x,y in yuriNEARBLOCKS():
        r=pygame.Rect(x*yuriC,y*yuriC,yuriC,yuriC)
        if yuriZ.colliderect(r):
            if yuriAA>0:yuriZ.bottom=r.top;yuriAA=0;yuriAB=True
            elif yuriAA<0:yuriZ.top=r.bottom;yuriAA=0

    # ── Enemies (host / singleplayer only) ────────────────────────────────────
    if NET_MODE!="client":
        for en in yuriAO:
            r=en["rect"]
            if"vy"not in en:en["vy"]=0
            if"on_ground"not in en:en["on_ground"]=False
            if"hop_timer"not in en:en["hop_timer"]=0
            en["vy"]+=yuriD
            if abs(r.x-yuriZ.x)<400:
                direction=1 if yuriZ.x>r.x else -1
                if en["on_ground"] and now_ms-en["hop_timer"]>600:
                    en["vy"]=yuriE*0.8;r.x+=direction*yuriC;en["hop_timer"]=now_ms
            r.y+=int(en["vy"]);en["on_ground"]=False
            for bx2 in range(r.centerx//yuriC-2,r.centerx//yuriC+3):
                for by2 in range(r.centery//yuriC-2,r.centery//yuriC+3):
                    if(bx2,by2) in yuriR:
                        br=pygame.Rect(bx2*yuriC,by2*yuriC,yuriC,yuriC)
                        if r.colliderect(br):
                            if en["vy"]>0:r.bottom=br.top;en["vy"]=0;en["on_ground"]=True
                            elif en["vy"]<0:r.top=br.bottom;en["vy"]=0
            if yuriZ.colliderect(r):
                yuriAF-=0.2
                if yuriAF<=0:
                    yuriZ.x,yuriZ.y=yuriY;yuriAA=0
                    yuriAK={k:0 for k in yuriAK};yuriAC=1;yuriAD=0;yuriAE=10;yuriAF=yuriAE

    # ── Portal ────────────────────────────────────────────────────────────────
    if yuriFU and not yuriFT and yuriZ.colliderect(yuriFU["rect"]):
        yuriFT=True;yuriDIM_PLAYER_X=yuriZ.x;yuriDIM_PLAYER_Y=yuriZ.y
        yuriZ.x=500;yuriZ.y=0;yuriAA=0;yuriFV=[500+yuriC*6,0]
        yuriFB.append({"msg":"Entered the 4th dimension.","time":now_ms})

    # ── Dim collapse FX ───────────────────────────────────────────────────────
    shake_x=shake_y=0
    if yuriFT:
        if yuriDIM_COLLAPSE:
            elapsed=now_ms-yuriDIM_COLLAPSE_TIMER
            if elapsed<3000:
                yuriDIM_BG_COLOR=(random.randint(0,255),random.randint(0,255),random.randint(0,255))
                shake_x=random.randint(-8,8);shake_y=random.randint(-8,8)
            elif elapsed<3500:
                ap=list(yuriDIM_BLOCKS.keys());at=[yuriDIM_BLOCKS[k] for k in ap]
                random.shuffle(at);yuriDIM_BLOCKS.clear()
                for pos,bt in zip(ap,at):yuriDIM_BLOCKS[pos]=bt
                yuriDIM_COLLAPSE=False;yuriDIM_BG_COLOR=(15,0,30)
            else:yuriDIM_COLLAPSE=False
        if now_ms-yuriDIM_FLASH_TIME>50000:
            yuriDIM_FLASH_TIME=now_ms
            yuriDIM_BG_COLOR=random.choice([(15,0,30),(30,0,0),(0,30,0),(0,0,40),(40,20,0),(20,0,40),(0,30,30)])
        yuriH.fill(yuriDIM_BG_COLOR)
        if len(yuriDIM_PARTICLES)<120:
            yuriDIM_PARTICLES.append({"x":random.randint(0,yuriA),"y":random.randint(0,yuriB),"size":random.randint(1,3),"speed":random.uniform(0.2,1.0),"alpha":random.randint(100,255)})
        for p in yuriDIM_PARTICLES:
            p["y"]+=p["speed"];p["alpha"]-=0.3
            if p["y"]>yuriB or p["alpha"]<=0:p["x"]=random.randint(0,yuriA);p["y"]=0;p["alpha"]=random.randint(150,255);p["speed"]=random.uniform(0.2,1.0)
            a=max(0,min(255,int(p["alpha"])));_ps=pygame.Surface((p["size"],p["size"]),pygame.SRCALPHA);_ps.fill((255,255,255,a));yuriH.blit(_ps,(int(p["x"]),int(p["y"])))
    else:
        yuriH.fill(yuriK)

    # ── Block rendering ───────────────────────────────────────────────────────
    for x,y,t in visible:
        bx_draw=x*yuriC-camx+shake_x
        by_draw=y*yuriC-camy+shake_y
        s=yuriC

        if t=="time_prism":
            pygame.draw.rect(yuriH,(20,20,20),(bx_draw,by_draw,s,s))
            prism_colors=[(255,0,0),(0,255,0),(0,0,255),(255,255,0),(255,0,255),(0,255,255),(255,128,0),(128,0,255)]
            cell=s//4
            for pi in range(4):
                for pj in range(4):
                    pc2=prism_colors[(pi*4+pj+(now_ms//300))%len(prism_colors)]
                    pygame.draw.rect(yuriH,pc2,(bx_draw+pi*cell,by_draw+pj*cell,cell,cell))
        elif t=="grass":
            pygame.draw.rect(yuriH,(120,80,40),(bx_draw,by_draw,s,s))
            pygame.draw.rect(yuriH,(60,180,75),(bx_draw,by_draw,s,s//3))
            pygame.draw.rect(yuriH,(80,200,90),(bx_draw+2,by_draw+2,s-4,s//3-4))
            for gx in range(3):pygame.draw.rect(yuriH,(40,160,55),(bx_draw+4+gx*8,by_draw+2,3,s//3-2))
            pygame.draw.rect(yuriH,(100,65,30),(bx_draw+2,by_draw+s//3+2,s-4,s-s//3-4))
            pygame.draw.line(yuriH,(90,55,25),(bx_draw+s//3,by_draw+s//3+2),(bx_draw+s//3,by_draw+s-2))
            pygame.draw.line(yuriH,(90,55,25),(bx_draw+2*s//3,by_draw+s//3+4),(bx_draw+2*s//3,by_draw+s-2))
            pygame.draw.rect(yuriH,(50,160,65),(bx_draw,by_draw,s,2))
            pygame.draw.rect(yuriH,(80,200,95),(bx_draw,by_draw,2,s//3))
        elif t=="dirt":
            pygame.draw.rect(yuriH,(120,80,40),(bx_draw,by_draw,s,s))
            pygame.draw.rect(yuriH,(100,65,30),(bx_draw+2,by_draw+2,s-4,s-4))
            for i2,(ox,oy) in enumerate([(3,3),(12,8),(5,14),(14,4),(8,12),(2,7),(11,2)]):
                dc=(105+i2*3,60+i2*2,25+i2*2);pygame.draw.rect(yuriH,dc,(bx_draw+ox,by_draw+oy,4,3))
            pygame.draw.rect(yuriH,(140,95,50),(bx_draw,by_draw,s,1));pygame.draw.rect(yuriH,(140,95,50),(bx_draw,by_draw,1,s))
        elif t=="stone":
            pygame.draw.rect(yuriH,(120,120,120),(bx_draw,by_draw,s,s))
            pygame.draw.rect(yuriH,(105,105,105),(bx_draw+2,by_draw+2,s-4,s-4))
            pygame.draw.line(yuriH,(90,90,90),(bx_draw+3,by_draw+s//2),(bx_draw+s//2-2,by_draw+3))
            pygame.draw.line(yuriH,(90,90,90),(bx_draw+s//2,by_draw+s-4),(bx_draw+s-3,by_draw+s//2+2))
            pygame.draw.rect(yuriH,(145,145,145),(bx_draw,by_draw,s,1));pygame.draw.rect(yuriH,(145,145,145),(bx_draw,by_draw,1,s))
            pygame.draw.rect(yuriH,(80,80,80),(bx_draw+s-1,by_draw,1,s));pygame.draw.rect(yuriH,(80,80,80),(bx_draw,by_draw+s-1,s,1))
        elif t=="wood":
            pygame.draw.rect(yuriH,(101,67,33),(bx_draw,by_draw,s,s))
            for ring in range(3):
                rc2=(101-ring*8,67-ring*5,33-ring*3);pygame.draw.rect(yuriH,rc2,(bx_draw+ring*3,by_draw+ring*3,s-ring*6,s-ring*6),1)
            for gy in range(0,s,4):pygame.draw.line(yuriH,(115,78,40),(bx_draw+1,by_draw+gy),(bx_draw+s-1,by_draw+gy))
            pygame.draw.rect(yuriH,(130,90,50),(bx_draw,by_draw,2,s));pygame.draw.rect(yuriH,(75,48,22),(bx_draw+s-2,by_draw,2,s))
        elif t=="leaves":
            pygame.draw.rect(yuriH,(20,100,20),(bx_draw,by_draw,s,s))
            for lx2 in range(0,s,5):
                for ly2 in range(0,s,5):
                    if(lx2+ly2)%10==0:pygame.draw.rect(yuriH,(34,139,34),(bx_draw+lx2,by_draw+ly2,4,4))
                    else:pygame.draw.rect(yuriH,(15,85,15),(bx_draw+lx2,by_draw+ly2,3,3))
            pygame.draw.rect(yuriH,(45,155,45),(bx_draw,by_draw,s,1));pygame.draw.rect(yuriH,(45,155,45),(bx_draw,by_draw,1,s))
        elif t=="coal":
            pygame.draw.rect(yuriH,(105,105,105),(bx_draw,by_draw,s,s))
            pygame.draw.rect(yuriH,(90,90,90),(bx_draw+2,by_draw+2,s-4,s-4))
            for cx3,cy3 in[(2,2),(9,1),(15,3),(1,8),(7,7),(13,6),(17,9),(2,13),(8,14),(14,12),(17,15),(5,17),(11,16)]:
                if cx3+3<s and cy3+3<s:pygame.draw.rect(yuriH,(22,22,22),(bx_draw+cx3,by_draw+cy3,4,3))
            pygame.draw.rect(yuriH,(135,135,135),(bx_draw,by_draw,s,1));pygame.draw.rect(yuriH,(135,135,135),(bx_draw,by_draw,1,s))
            pygame.draw.rect(yuriH,(70,70,70),(bx_draw+s-1,by_draw,1,s));pygame.draw.rect(yuriH,(70,70,70),(bx_draw,by_draw+s-1,s,1))
        elif t=="iron":
            pygame.draw.rect(yuriH,(105,105,105),(bx_draw,by_draw,s,s))
            pygame.draw.rect(yuriH,(90,90,90),(bx_draw+2,by_draw+2,s-4,s-4))
            for ix2,iy2 in[(2,2),(10,1),(16,3),(1,9),(7,6),(13,5),(17,8),(3,14),(9,13),(15,11)]:
                if ix2+4<s and iy2+4<s:
                    pygame.draw.rect(yuriH,(175,110,55),(bx_draw+ix2,by_draw+iy2,4,4))
                    pygame.draw.rect(yuriH,(210,150,80),(bx_draw+ix2,by_draw+iy2,3,2))
            pygame.draw.rect(yuriH,(135,135,135),(bx_draw,by_draw,s,1));pygame.draw.rect(yuriH,(135,135,135),(bx_draw,by_draw,1,s))
            pygame.draw.rect(yuriH,(70,70,70),(bx_draw+s-1,by_draw,1,s));pygame.draw.rect(yuriH,(70,70,70),(bx_draw,by_draw+s-1,s,1))
        elif t=="diamond":
            pygame.draw.rect(yuriH,(105,105,105),(bx_draw,by_draw,s,s))
            pygame.draw.rect(yuriH,(90,90,90),(bx_draw+2,by_draw+2,s-4,s-4))
            for dx2,dy2 in[(2,3),(10,1),(16,4),(1,10),(7,7),(13,6),(18,9),(3,15),(9,13)]:
                if dx2+4<s and dy2+4<s:
                    pygame.draw.rect(yuriH,(0,170,190),(bx_draw+dx2,by_draw+dy2,4,4))
                    pygame.draw.rect(yuriH,(140,255,255),(bx_draw+dx2+1,by_draw+dy2,2,1))
            pygame.draw.rect(yuriH,(135,135,135),(bx_draw,by_draw,s,1));pygame.draw.rect(yuriH,(135,135,135),(bx_draw,by_draw,1,s))
            pygame.draw.rect(yuriH,(70,70,70),(bx_draw+s-1,by_draw,1,s));pygame.draw.rect(yuriH,(70,70,70),(bx_draw,by_draw+s-1,s,1))
        elif t=="bedrock":
            pygame.draw.rect(yuriH,(40,40,40),(bx_draw,by_draw,s,s))
            for bpx,bpy,bpw,bph in[(2,2,6,5),(10,1,5,6),(1,10,7,4),(11,9,5,5),(5,5,4,4)]:
                pygame.draw.rect(yuriH,(55,55,55),(bx_draw+bpx,by_draw+bpy,bpw,bph))
        elif t=="coal_block":
            pygame.draw.rect(yuriH,(20,20,20),(bx_draw,by_draw,s,s))
            pygame.draw.rect(yuriH,(30,30,30),(bx_draw+2,by_draw+2,s//2-2,s//2-2))
            pygame.draw.rect(yuriH,(30,30,30),(bx_draw+s//2+1,by_draw+2,s//2-3,s//2-2))
            pygame.draw.rect(yuriH,(30,30,30),(bx_draw+2,by_draw+s//2+1,s//2-2,s//2-3))
            pygame.draw.rect(yuriH,(30,30,30),(bx_draw+s//2+1,by_draw+s//2+1,s//2-3,s//2-3))
        elif t=="iron_block":
            pygame.draw.rect(yuriH,(180,180,180),(bx_draw,by_draw,s,s))
            pygame.draw.rect(yuriH,(160,160,165),(bx_draw+2,by_draw+2,s//2-2,s//2-2))
            pygame.draw.rect(yuriH,(160,160,165),(bx_draw+s//2+1,by_draw+2,s//2-3,s//2-2))
            pygame.draw.rect(yuriH,(160,160,165),(bx_draw+2,by_draw+s//2+1,s//2-2,s//2-3))
            pygame.draw.rect(yuriH,(160,160,165),(bx_draw+s//2+1,by_draw+s//2+1,s//2-3,s//2-3))
            pygame.draw.rect(yuriH,(210,210,215),(bx_draw,by_draw,s,1));pygame.draw.rect(yuriH,(210,210,215),(bx_draw,by_draw,1,s))
        elif t=="torch":
            t_cx=bx_draw+s//2
            pygame.draw.rect(yuriH,(90,60,20),(t_cx-2,by_draw+s//2,4,s//2-2))
            pygame.draw.rect(yuriH,(255,120,0),(t_cx-3,by_draw+s//4,6,8))
            pygame.draw.rect(yuriH,(255,200,0),(t_cx-2,by_draw+s//4-2,4,6))
            pygame.draw.rect(yuriH,(255,255,180),(t_cx-1,by_draw+s//4-3,2,3))
        else:
            col=ITEM_COLORS.get(t,yuriEA)
            pygame.draw.rect(yuriH,col,(bx_draw,by_draw,s,s))
            pygame.draw.rect(yuriH,tuple(min(255,c+30)for c in col),(bx_draw,by_draw,s,1))
            pygame.draw.rect(yuriH,tuple(min(255,c+30)for c in col),(bx_draw,by_draw,1,s))
            pygame.draw.rect(yuriH,tuple(max(0,c-30)for c in col),(bx_draw+s-1,by_draw,1,s))
            pygame.draw.rect(yuriH,tuple(max(0,c-30)for c in col),(bx_draw,by_draw+s-1,s,1))

        if t!="torch":
            light=yuriLIGHT.get((x,y),20);dark_alpha=255-light
            if dark_alpha>10:
                dark_alpha=((dark_alpha+8)//16)*16;yuriH.blit(get_dark(min(240,dark_alpha)),(bx_draw,by_draw))

    # ── Underground darkening ──────────────────────────────────────────────────
    if not yuriFT:
        surface_y=None
        for sy in range(py-30,py+5):
            if(px,sy) in yuriR:surface_y=sy;break
        if surface_y is not None:
            depth_blocks=max(0,py-surface_y-1);sky_dark=min(210,depth_blocks*20)
            if sky_dark>10:
                torch_light=0
                for tx2 in range(px-7,px+8):
                    for ty2 in range(py-7,py+8):
                        if yuriR.get((tx2,ty2))=="torch":
                            dist=max(1,abs(tx2-px)+abs(ty2-py));torch_light=max(torch_light,220-dist*30)
                sky_dark=max(0,sky_dark-torch_light)
            if sky_dark>10:
                sky_surf=pygame.Surface((yuriA,yuriB),pygame.SRCALPHA);sky_surf.fill((0,0,0,sky_dark));yuriH.blit(sky_surf,(0,0))

    # ── Peek effect ───────────────────────────────────────────────────────────
    if not yuriFT and yuriPEEK:
        peek_elapsed=now_ms-yuriPEEK_TIMER
        if peek_elapsed>5000:yuriPEEK=False
        else:
            fade=1.0-peek_elapsed/5000;flicker=0.7+0.3*abs(math.sin(peek_elapsed*0.015))
            alpha=int(210*fade*flicker);bg=yuriDIM_BG_COLOR
            dim_surf=pygame.Surface((yuriA,yuriB),pygame.SRCALPHA);dim_surf.fill((bg[0],bg[1],bg[2],alpha));yuriH.blit(dim_surf,(0,0))

    # ── Portal ────────────────────────────────────────────────────────────────
    if yuriFT:
        for en in yuriAO:
            r=en["rect"]
            fs=pygame.Surface((r.width,r.height),pygame.SRCALPHA);fs.fill((150,0,200,150));yuriH.blit(fs,(r.x-camx,r.y-camy))
        pulse=abs((now_ms%1000)-500)/500;pc=int(80+175*pulse)
        exit_x=yuriFV[0]if yuriFV else 500;exit_y=(yuriFV[1]if yuriFV else 0)-yuriC*2
        exit_real=pygame.Rect(exit_x,exit_y,yuriC*2,yuriC*3)
        pygame.draw.rect(yuriH,(pc,0,pc),(exit_x-camx,exit_y-camy,yuriC*2,yuriC*3))
        pygame.draw.rect(yuriH,(255,0,255),(exit_x-camx,exit_y-camy,yuriC*2,yuriC*3),3)
        if yuriZ.colliderect(exit_real):
            yuriFT=False;yuriZ.x=yuriDIM_PLAYER_X;yuriZ.y=yuriDIM_PLAYER_Y;yuriAA=0;yuriFU=None
    else:
        if yuriFU:
            pulse=abs((now_ms%1000)-500)/500;pc=int(80+175*pulse)
            pygame.draw.rect(yuriH,(pc,0,pc),(yuriFU["rect"].x-camx,yuriFU["rect"].y-camy,yuriC*2,yuriC*3))
            pygame.draw.rect(yuriH,(255,0,255),(yuriFU["rect"].x-camx,yuriFU["rect"].y-camy,yuriC*2,yuriC*3),3)

    # ── Draw remote players ───────────────────────────────────────────────────
    with NET_LOCK:
        rp_snapshot=dict(NET_REMOTE_PLAYERS)
    for pid,pd in rp_snapshot.items():
        if NET_MODE=="host" and pid==0:continue
        if NET_MODE=="client" and pid==NET_MY_ID:continue
        rx=pd["x"]-camx;ry=pd["y"]-camy
        pcol=PLAYER_COLORS[pd.get("color_idx",0)%len(PLAYER_COLORS)]
        pygame.draw.rect(yuriH,pcol,(rx,ry,30,40))
        pname_s=yuriJ.render(pd["name"],True,(255,255,255))
        pname_bg=pygame.Surface((pname_s.get_width()+6,pname_s.get_height()+2));pname_bg.set_alpha(140);pname_bg.fill((0,0,0))
        yuriH.blit(pname_bg,(rx+15-pname_s.get_width()//2-3,ry-23))
        yuriH.blit(pname_s,(rx+15-pname_s.get_width()//2,ry-22))

    # ── Draw local player ─────────────────────────────────────────────────────
    if yuriFF=="time_gear":
        prism_cols=[(255,0,0),(255,128,0),(255,255,0),(0,255,0),(0,255,255),(0,0,255),(180,0,255)]
        player_col=prism_cols[(now_ms//80)%len(prism_cols)]
    elif yuriFF:
        gear_colors={"helmet":yuriEU,"diamond_helmet":yuriFH,"wood_gear":yuriFO,"stone_gear":yuriFS,"coal_gear":yuriFP,"iron_gear":yuriFQ,"diamond_gear":yuriFR}
        player_col=gear_colors.get(yuriFF,(0,120,255))
    else:
        player_col=(0,120,255)
    pygame.draw.rect(yuriH,player_col,(yuriZ.x-camx,yuriZ.y-camy,yuriZ.width,yuriZ.height))
    name_surf=yuriJ.render(yuriW,True,(255,255,255))
    name_bg=pygame.Surface((name_surf.get_width()+6,name_surf.get_height()+2));name_bg.set_alpha(150);name_bg.fill((0,0,0))
    name_x=yuriZ.x-camx+yuriZ.width//2-name_surf.get_width()//2;name_y=yuriZ.y-camy-25
    yuriH.blit(name_bg,(name_x-3,name_y-1));yuriH.blit(name_surf,(name_x,name_y))

    # ── Draw enemies ──────────────────────────────────────────────────────────
    for en in yuriAO:
        r=en["rect"];pygame.draw.rect(yuriH,(0,200,0),(r.x-camx,r.y-camy,r.width,r.height))

    # ── HUD ───────────────────────────────────────────────────────────────────
    hud_x=10;hud_y=10
    pygame.draw.rect(yuriH,(60,0,0),(hud_x,hud_y,204,20))
    pygame.draw.rect(yuriH,(220,0,0),(hud_x+2,hud_y+2,int(200*max(0,yuriAF)/max(1,yuriAE)),16))
    pygame.draw.rect(yuriH,(255,255,255),(hud_x,hud_y,204,20),2)
    yuriH.blit(yuriJ.render(f"HP {int(yuriAF)}/{yuriAE}",True,(255,255,255)),(hud_x+4,hud_y+2))
    pygame.draw.rect(yuriH,(0,0,60),(hud_x,hud_y+26,204,14))
    pygame.draw.rect(yuriH,(0,120,255),(hud_x+2,hud_y+28,int(200*min(1,yuriAD/max(1,yuriAG(yuriAC)))),10))
    pygame.draw.rect(yuriH,(255,255,255),(hud_x,hud_y+26,204,14),2)
    yuriH.blit(yuriJ.render(f"LV {yuriAC}",True,(255,255,255)),(hud_x+4,hud_y+44))

    # ── LAN status badge ──────────────────────────────────────────────────────
    if NET_MODE=="host":
        with NET_LOCK:n_clients=len(NET_CLIENTS)
        badge=yuriJ.render(f"LAN HOST  {NET_HOST_IP}:{NET_PORT}  ({n_clients} joined)",True,(0,255,120))
        yuriH.blit(badge,(yuriA//2-badge.get_width()//2,4))
    elif NET_MODE=="client":
        badge=yuriJ.render("LAN CLIENT",True,(100,200,255))
        yuriH.blit(badge,(yuriA//2-badge.get_width()//2,4))

    # ── Hotbar ────────────────────────────────────────────────────────────────
    for i in range(yuriEB):
        r=yuriEC[i];yuriH.blit(yuriDX_inv[i],r.topleft)
        if i==yuriEE:pygame.draw.rect(yuriH,(255,255,0),r,3)
        if yuriED[i]:
            if yuriED[i]=="sword":
                pygame.draw.rect(yuriH,(200,200,200),(r.x+10,r.y+10,30,30))
                pygame.draw.polygon(yuriH,(150,150,150),[(r.x+15,r.y+35),(r.x+35,r.y+15),(r.x+25,r.y+15),(r.x+25,r.y+10),(r.x+20,r.y+10),(r.x+15,r.y+25)])
            else:
                item_name=yuriED[i]
                pygame.draw.rect(yuriH,ITEM_COLORS.get(item_name,(100,100,100)),(r.x+5,r.y+5,40,30))
                ej=yuriJ.render(f"{yuriAK.get(item_name,0)}",True,(255,255,255))
                em=pygame.Surface((ej.get_width()+4,ej.get_height()+2));em.fill((0,0,0));em.blit(ej,(2,1))
                yuriH.blit(em,(r.x+5,r.y+30))

    # ── Crafting overlay ──────────────────────────────────────────────────────
    if yuriEP:
        overlay=pygame.Surface((yuriA,yuriB));overlay.set_alpha(180);overlay.fill((0,0,0));yuriH.blit(overlay,(0,0))
        grid_x=yuriA//2-90;grid_y=yuriB//2-90
        for r in range(3):
            for c in range(3):
                cell=pygame.Rect(grid_x+c*60,grid_y+r*60,55,55)
                pygame.draw.rect(yuriH,(100,100,100),cell);pygame.draw.rect(yuriH,(255,255,255),cell,2)
                if yuriEQ[r][c]:
                    pygame.draw.rect(yuriH,ITEM_COLORS.get(yuriEQ[r][c],(100,100,100)),(cell.x+5,cell.y+5,45,45))
                    yuriH.blit(yuriJ.render(yuriEQ[r][c][:6],True,(255,255,255)),(cell.x+4,cell.y+38))
        craft_btn=pygame.Rect(yuriA//2-50,yuriB//2+100,100,40)
        pygame.draw.rect(yuriH,(0,200,0),craft_btn);pygame.draw.rect(yuriH,(255,255,255),craft_btn,2)
        yuriH.blit(yuriJ.render("CRAFT",True,(255,255,255)),(craft_btn.x+20,craft_btn.y+10))
        result=yuriES()
        if result:
            preview=pygame.Rect(yuriA//2+80,yuriB//2+95,55,55)
            pygame.draw.rect(yuriH,(60,60,60),preview);pygame.draw.rect(yuriH,(0,255,0),preview,2)
            pygame.draw.rect(yuriH,ITEM_COLORS.get(result,(100,100,100)),(preview.x+5,preview.y+5,45,35))
            yuriH.blit(yuriJ.render(result[:8],True,(255,255,255)),(preview.x+3,preview.y+38))

    # ── TNT fuse ──────────────────────────────────────────────────────────────
    for tnt in yuriER:
        elapsed=(now_ms-tnt["time"])/1000;size=int(30+elapsed*5);flash=int(elapsed*4)%2==0
        pygame.draw.rect(yuriH,(255,200,0)if flash else(255,100,0),(tnt["x"]-camx,tnt["y"]-camy,size,size))

    # ── Chat ──────────────────────────────────────────────────────────────────
    if yuriEZ or yuriFB:
        current_time=now_ms
        yuriFB=[m for m in yuriFB if current_time-m["time"]<yuriFC]
        chat_y=yuriB-150
        for i,msg_obj in enumerate(yuriFB[-5:]):
            age=current_time-msg_obj["time"]
            alpha=255 if age<yuriFC-1000 else int(255*(yuriFC-age)/1000)
            chat_bg=pygame.Surface((500,25));chat_bg.set_alpha(min(150,alpha));chat_bg.fill((0,0,0))
            yuriH.blit(chat_bg,(10,chat_y+i*27))
            ms=yuriJ.render(msg_obj["msg"],True,(255,255,255));ms.set_alpha(alpha);yuriH.blit(ms,(15,chat_y+i*27+3))
    if yuriEZ:
        input_bg=pygame.Surface((yuriA-20,35));input_bg.set_alpha(200);input_bg.fill((0,0,0))
        yuriH.blit(input_bg,(10,yuriB-40));pygame.draw.rect(yuriH,(255,255,255),(10,yuriB-40,yuriA-20,35),2)
        yuriH.blit(yuriJ.render(f"> {yuriFA}{'_' if now_ms%1000<500 else ' '}",True,(255,255,255)),(15,yuriB-35))

    # ── Inventory overlay ─────────────────────────────────────────────────────
    if yuriFD:
        overlay=pygame.Surface((yuriA,yuriB));overlay.set_alpha(180);overlay.fill((0,0,0));yuriH.blit(overlay,(0,0))
        inv_x=yuriA//2-270;inv_y=yuriB//2-150
        yuriH.blit(yuriJ.render("Inventory",True,(255,255,255)),(inv_x,inv_y-30))
        for r in range(4):
            for c in range(9):
                cell=pygame.Rect(inv_x+c*60,inv_y+r*60,55,55)
                pygame.draw.rect(yuriH,(80,80,80),cell);pygame.draw.rect(yuriH,(200,200,200),cell,2)
                if yuriFE[r][c]:
                    if isinstance(yuriFE[r][c],str):yuriFE[r][c]={"item":yuriFE[r][c],"count":1}
                    item_name=yuriFE[r][c]["item"];item_count=yuriFE[r][c]["count"]
                    pygame.draw.rect(yuriH,ITEM_COLORS.get(item_name,(100,100,100)),(cell.x+5,cell.y+5,45,30))
                    yuriH.blit(yuriJ.render(str(item_count),True,(255,255,255)),(cell.x+5,cell.y+35))
        yuriH.blit(yuriJ.render("Hotbar",True,(255,255,255)),(inv_x,inv_y+250))
        for i in range(9):
            hb=pygame.Rect(inv_x+i*60,inv_y+260,55,55)
            pygame.draw.rect(yuriH,(60,60,60),hb)
            pygame.draw.rect(yuriH,(255,255,0)if i==yuriEE else(200,200,200),hb,2)
            if yuriED[i]:
                if yuriED[i]=="sword":pygame.draw.rect(yuriH,(200,200,200),(hb.x+10,hb.y+10,35,35))
                else:
                    pygame.draw.rect(yuriH,ITEM_COLORS.get(yuriED[i],(100,100,100)),(hb.x+5,hb.y+5,45,30))
                    yuriH.blit(yuriJ.render(str(yuriAK.get(yuriED[i],0)),True,(255,255,255)),(hb.x+5,hb.y+35))
        yuriH.blit(yuriJ.render("Gear Set",True,(255,255,255)),(inv_x-80,inv_y+30))
        armor=pygame.Rect(inv_x-80,inv_y+60,55,55)
        pygame.draw.rect(yuriH,(80,80,80),armor);pygame.draw.rect(yuriH,(200,200,200),armor,2)
        if yuriFF:
            pygame.draw.rect(yuriH,ITEM_COLORS.get(yuriFF,yuriEU),(armor.x+5,armor.y+5,45,45))
            yuriH.blit(yuriJ.render(yuriFF[:8],True,(255,255,255)),(armor.x+2,armor.y+38))
        if yuriFG:
            mx2,my2=pygame.mouse.get_pos()
            item_name=yuriFG["item"]if isinstance(yuriFG,dict)else yuriFG
            pygame.draw.rect(yuriH,ITEM_COLORS.get(item_name,(100,100,100)),(mx2-20,my2-20,40,40))
            if isinstance(yuriFG,dict):yuriH.blit(yuriJ.render(str(yuriFG["count"]),True,(255,255,255)),(mx2-15,my2+15))

    pygame.display.flip()
    yuriI.tick(60)

