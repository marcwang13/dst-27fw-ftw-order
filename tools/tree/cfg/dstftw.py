REPO='/home/claude/dst-27fw-ftw-order'; KEY='dst-27fw-ftw'
TITLE='DESCENTE 27FW 鞋類 系列樹狀圖'; WM='DESCENTE'; H1='27FW 鞋類 系列樹狀圖'
LINK='https://marcwang13.github.io/dst-27fw-ftw-order/'; PDF='DESCENTE_27FW_鞋類_系列樹狀圖.pdf'
ROOT='DESCENTE 27FW'; ROOTSUB='鞋類訂貨'; COLS=1
SALES_BRAND='DESCENTE'; SALES_CHAINS=('直營','動力','雷根')
def SALES_LINE(mc,cd):
    if mc!='FTW': return None
    return {'R':'跑鞋','L':'休閒鞋','H':'休閒鞋'}.get(cd[5:6] if len(cd)>5 else '','其他（過季鞋款）')
FOOT='資料來源：DESCENTE 27FW 鞋類訂貨系統，2026/12 版。品類銷售佔比＝WHL 系統直營門市＋經銷（動力、雷根）2025/12–2026/11。建議售價＝台灣建議售價（NTD）。角色標籤為艾盟仕內部判斷，供選貨參考。'
def series(x): return 'SEASONAL '+x['sheet'] if x['theme']=='SEASONAL' else x['theme']
def intro(name,v): return ''
SH=lambda s:(lambda x:x['sheet']==s)
BOOKS=[dict(k='ftw',t='鞋款',sub='Footwear',season='27FW',col='#8a5a2b',mc='FTW',lines=[
  dict(name='跑鞋',match=SH('跑鞋'),t='ENERZITE 緩震跑鞋與好穿脫的 EASY。'),
  dict(name='休閒鞋',match=SH('休閒鞋'),sl='休閒鞋',snote='含拖鞋',t='CHRON 復刻、SN 球場鞋與季節款。'),
  dict(name='拖鞋',match=SH('拖鞋'),sl='休閒鞋',snote='與休閒鞋合計',t='緩震拖鞋。'),
])]
P={
'ENERZITE':dict(role='主力',pos='跑鞋佔去年鞋款銷售 4 成，ENERZITE 是跑鞋線主力。',intro='升級 Z FOAM 緩震的日常跑鞋，延續款。'),
'EASY':dict(role='入門走量',pos='好穿脫、價位親民的日常跑鞋。',intro='ZEROMOTION 好穿脫日常跑鞋，延續款。'),
'CHRON':dict(role='主力',pos='休閒鞋佔去年鞋款銷售近 5 成，CHRON 復刻是生活鞋主力。',intro='DESCENTE CHRON 經典復刻跑鞋與懶人鞋，延續款。'),
'SN':dict(role='長銷基本',pos='日常球場鞋，色多好搭。',intro='SN 日常球場休閒鞋，延續款。'),
'SEASONAL 休閒鞋':dict(role='新品',pos='季節新款休閒鞋，建議少量試單。',intro='季節新款休閒鞋。'),
'SEASONAL 拖鞋':dict(role='加購小物',pos='拖鞋佔去年鞋款銷售約 1 成，加購款。',intro='緩震拖鞋，延續款。'),
}
