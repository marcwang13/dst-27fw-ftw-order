# DESCENTE 27FW Early Buy 鞋類 下單指南
# ★ 銷售主力＝專賣店 DESCENTE 鞋款 2025/12–2026/11 賣最好的系列；☆ 銷售推薦＝其次（只寫佔比）。
import os, runpy
_here = os.path.dirname(os.path.abspath(__file__))
WHY_STATS = runpy.run_path(os.path.join(_here, '../dst_why.py'))['WHY_STATS']
ROOT_REL = '../../..'
TREE = 'tree'
OUT = 'guide/index.html'
TITLE = 'DESCENTE 27FW Early Buy 鞋類下單指南'
WM = 'DESCENTE'
H1 = '27FW Early Buy 鞋類下單指南'
SUB = 'Early Buy 鞋類 經銷訂貨'
DEADLINE = ''
ACC = '#0a3f94'
G1, G2 = '★ 銷售主力', '☆ 銷售推薦'
L1 = '專賣店賣最好的鞋款系列'
L2 = '依專賣店過往銷售挑出的好賣款'
GR = {
 'SS313RRN76': [1, 'ENERZITE 佔鞋款銷量約 3 成，SUPER V6 是跑鞋主力。'],
 'SS313LCR71': [1, 'CHRON 復刻是生活鞋主力，佔鞋款銷量約 16%。'],
 'SS323LSN72': [1, 'DRIBBLE NEO 日常鞋，5 色好搭。'],
 'SS323LSN71': [2, 'CHRON TEMPO 懶人鞋，好穿脫。'],
 'SS313RRN82': [2, 'EASY 日常跑鞋，價位親民。'],
 'SS323LSD71': [2, '拖鞋佔鞋款約 1 成，DUOREST 好加購。'],
}
WHY = dict(short='運動的人變多', h2='為什麼值得下：運動的人變多，買運動用品的錢也最多', stats=WHY_STATS,
  concl='運動的人一年比一年多，跑鞋和生活鞋兩邊都有客人。Early Buy 先把 ENERZITE、CHRON 主力排好，旺季前就有貨。')
OURS = dict(short='去年 4 個重點', h2='專賣店賣得好的是什麼', lead='DESCENTE 鞋款在專賣店的銷售，2025/12–2026/11。挑出會影響這次下單的 4 點。',
  pts=[('46%', '休閒鞋佔鞋款銷售近一半。', 'CHRON、DRIBBLE NEO 先下。'),
       ('43%', '跑鞋佔鞋款銷售 4 成以上，ENERZITE 約 3 成。', 'ENERZITE SUPER V6 主力尺寸下足。'),
       ('10%', '拖鞋佔鞋款約 1 成。', '拖鞋放鞋區旁加購。'),
       ('中性', '鞋款幾乎都是中性尺寸段。', '尺寸照男女客比例配。')])
HOW = {
 'ENERZITE': '跑鞋主力，主力尺寸下足。',
 'EASY': '入門日常跑鞋。',
 'SN': '日常鞋，色多好搭。',
 'SEASONAL 休閒鞋': '女款新配色。',
 'CHRON': '生活鞋主力。',
 'SEASONAL 拖鞋': '加購款。',
}
STORES = [
 ('品牌專賣店', 'DESCENTE 專賣店', ['★ 銷售主力全下。', '跑鞋、生活鞋、拖鞋都要有。']),
 ('運動多品牌店、百貨櫃', '跟其他運動品牌放同一區', ['ENERZITE、CHRON 先下。', '拖鞋好加購。']),
 ('跑步專門店', '跑者客群', ['ENERZITE、EASY 為主。', '尺寸下在主力碼。']),
]
CHECK = ['★ 銷售主力有沒有排進去？', '跑鞋、休閒鞋都有排。', '尺寸下在主力碼。']
