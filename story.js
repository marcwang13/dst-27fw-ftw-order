/* DESCENTE 27FW 鞋類 季節商品資訊（依原廠 FTW Pre-order 資料整理）
   只放商品本身的資訊（系列、品項、尺寸、上市月份）。不放價格、銷售目標、折扣。 */
window.SEASON_STORY = {
  season: {
    title: '27FW 鞋類 商品資訊',
    lead: '這次鞋類 Pre-order 有 10 款：性能跑鞋（ENERZITE、EASY）3 款，生活線（CHRON、SN、SEASONAL）休閒鞋、競速鞋、懶人鞋和拖鞋 7 款。5 月起陸續上市。',
    sections: [
      {
        h: '系列一覽',
        note: '月份為預計上市月份；尺寸以商品卡為準。',
        table: {
          head: ['系列', '線別', '款式', '尺寸', '月份'],
          rows: [
            ['ENERZITE', '性能', 'ENERZITE SUPER V6 跑鞋', '220–300', '5月'],
            ['EASY', '性能', 'EASY SUPER ZEROMOTION、RUN STEP V3 跑鞋', '230–290', '7月'],
            ['CHRON', '生活', 'CHRON RACER 競速鞋、CHRON TEMPO 懶人鞋', '220–290', '6月'],
            ['SN', '生活', 'DRIBBLE NEO 休閒鞋（5 色）', '220–290', '5月'],
            ['SEASONAL', '生活', 'KINETIC MJ 休閒鞋（女）、DUOREST／ICINGNAS+／TEMPERPRO 拖鞋', '220–290', '5月']
          ]
        }
      },
      {
        h: '各系列重點',
        cards: [
          { t: 'ENERZITE／EASY 性能跑鞋', pick: [{ theme: 'ENERZITE', n: 2 }, { theme: 'EASY', n: 2 }], b: [
            'ENERZITE SUPER V6：性能跑鞋延續款，尺寸到 300',
            'EASY 系列兩款 7 月上市，日常慢跑與入門訓練',
            '產地越南'
          ] },
          { t: 'CHRON', pick: [{ theme: 'CHRON', n: 3 }], b: [
            'CHRON RACER：復古競速鞋型',
            'CHRON TEMPO：懶人鞋，好穿脫',
            '6 月上市'
          ] },
          { t: 'SN DRIBBLE NEO', pick: [{ theme: 'SN', n: 5 }], b: [
            '生活休閒鞋，這次開 5 個顏色',
            '男女都能穿，尺寸 220–290'
          ] },
          { t: 'SEASONAL', pick: [{ theme: 'SEASONAL', n: 4 }], b: [
            'KINETIC MJ：女款休閒鞋，尺寸 230–260',
            '三款拖鞋 DUOREST、ICINGNAS+、TEMPERPRO，尺寸以 10 為一級',
            '拖鞋產地中國'
          ] }
        ]
      }
    ],
    foot: '資料來源：DESCENTE 27FW FTW Pre-order 原廠資料。實際到貨與規格以原廠為準。'
  }
};
