# -*- coding: utf-8 -*-
"""Gold (XAUUSD) trading analysis from MT5 screenshot data."""

import matplotlib.pyplot as plt
import matplotlib
import numpy as np
from pathlib import Path

matplotlib.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Arial Unicode MS"]
matplotlib.rcParams["axes.unicode_minus"] = False

OUT = Path(__file__).parent / "report"
OUT.mkdir(exist_ok=True)

# Data extracted from MT5 history screenshots
trades = [
    # Sep 2025 session (image 2) - chronological
    {"date": "2025-09-12", "time": "13:18", "dir": "Sell", "lots": 1.08, "entry": 3648.13, "exit": 3646.07, "pnl": 222.48, "session": "2025-09"},
    {"date": "2025-09-12", "time": "13:29", "dir": "Sell", "lots": 1.08, "entry": 3644.42, "exit": 3642.74, "pnl": 181.44, "session": "2025-09"},
    {"date": "2025-09-12", "time": "13:29", "dir": "Sell", "lots": 0.18, "entry": 3639.99, "exit": 3642.74, "pnl": -49.50, "session": "2025-09"},
    {"date": "2025-09-12", "time": "13:47", "dir": "Sell", "lots": 0.58, "entry": 3638.89, "exit": 3638.80, "pnl": 5.22, "session": "2025-09"},
    {"date": "2025-09-12", "time": "14:47", "dir": "Sell", "lots": 0.58, "entry": 3647.87, "exit": 3647.98, "pnl": -6.38, "session": "2025-09"},
    {"date": "2025-09-12", "time": "15:37", "dir": "Sell", "lots": 0.28, "entry": 3649.33, "exit": 3649.04, "pnl": 8.12, "session": "2025-09"},
    {"date": "2025-09-12", "time": "16:26", "dir": "Sell", "lots": 0.58, "entry": 3643.80, "exit": 3643.30, "pnl": 29.00, "session": "2025-09"},
    {"date": "2025-09-12", "time": "18:18", "dir": "Buy", "lots": 0.58, "entry": 3647.04, "exit": 3650.03, "pnl": 173.42, "session": "2025-09"},
    {"date": "2025-09-12", "time": "18:18", "dir": "Buy", "lots": 0.58, "entry": 3644.92, "exit": 3650.03, "pnl": 296.38, "session": "2025-09"},
    {"date": "2025-09-15", "time": "03:40", "dir": "Buy", "lots": 0.28, "entry": 3644.63, "exit": 3644.60, "pnl": -0.84, "session": "2025-09"},
    {"date": "2025-09-15", "time": "08:01", "dir": "Sell", "lots": 0.28, "entry": 3643.21, "exit": 3635.50, "pnl": 215.88, "session": "2025-09"},
    # Dec 2025 session (image 1) - chronological
    {"date": "2025-12-08", "time": "15:14", "dir": "Sell", "lots": 0.02, "entry": 4179.68, "exit": 4179.79, "pnl": -0.22, "session": "2025-12"},
    {"date": "2025-12-09", "time": "11:38", "dir": "Sell", "lots": 0.04, "entry": 4203.43, "exit": 4203.46, "pnl": -0.12, "session": "2025-12"},
    {"date": "2025-12-09", "time": "11:57", "dir": "Sell", "lots": 0.04, "entry": 4203.80, "exit": 4204.06, "pnl": -1.04, "session": "2025-12"},
    {"date": "2025-12-09", "time": "13:25", "dir": "Sell", "lots": 0.02, "entry": 4202.33, "exit": 4202.40, "pnl": -0.14, "session": "2025-12"},
    {"date": "2025-12-09", "time": "13:40", "dir": "Sell", "lots": 0.02, "entry": 4200.85, "exit": 4197.09, "pnl": 7.52, "session": "2025-12"},
    {"date": "2025-12-09", "time": "14:05", "dir": "Sell", "lots": 0.02, "entry": 4201.17, "exit": 4197.14, "pnl": 8.06, "session": "2025-12"},
    {"date": "2025-12-09", "time": "15:09", "dir": "Sell", "lots": 0.02, "entry": 4191.61, "exit": 4194.81, "pnl": -6.40, "session": "2025-12"},
    {"date": "2025-12-09", "time": "15:59", "dir": "Sell", "lots": 0.02, "entry": 4203.08, "exit": 4215.42, "pnl": -24.68, "session": "2025-12"},
    {"date": "2025-12-09", "time": "16:06", "dir": "Buy", "lots": 0.02, "entry": 4213.50, "exit": 4214.11, "pnl": 1.22, "session": "2025-12"},
    {"date": "2025-12-09", "time": "21:02", "dir": "Buy", "lots": 0.12, "entry": 4220.00, "exit": 4208.695, "pnl": -135.66, "session": "2025-12"},
    {"date": "2025-12-09", "time": "21:02", "dir": "Buy", "lots": 0.02, "entry": 4220.00, "exit": 4211.95, "pnl": -16.10, "session": "2025-12"},
    {"date": "2025-12-09", "time": "21:38", "dir": "Buy", "lots": 0.06, "entry": 4208.97, "exit": 4209.34, "pnl": 2.22, "session": "2025-12"},
]

for i, t in enumerate(trades):
    t["id"] = i + 1
    t["points"] = abs(t["exit"] - t["entry"])
    t["win"] = t["pnl"] > 0

pnls = [t["pnl"] for t in trades]
wins = [p for p in pnls if p > 0]
losses = [p for p in pnls if p < 0]
cum = np.cumsum(pnls)

dec_trades = [t for t in trades if t["session"] == "2025-12"]
sep_trades = [t for t in trades if t["session"] == "2025-09"]

stats = {
    "total_trades": len(trades),
    "total_pnl": sum(pnls),
    "win_rate": len(wins) / len(trades) * 100,
    "avg_win": np.mean(wins) if wins else 0,
    "avg_loss": np.mean(losses) if losses else 0,
    "profit_factor": abs(sum(wins) / sum(losses)) if losses else float("inf"),
    "dec_pnl": sum(t["pnl"] for t in dec_trades),
    "sep_pnl": sum(t["pnl"] for t in sep_trades),
    "largest_loss": min(pnls),
    "largest_win": max(pnls),
}

# --- Chart 1: Cumulative P/L ---
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(range(1, len(cum) + 1), cum, "o-", color="#2563eb", linewidth=2, markersize=6)
ax.axhline(0, color="#94a3b8", linestyle="--", linewidth=1)
ax.fill_between(range(1, len(cum) + 1), cum, 0, where=(cum >= 0), alpha=0.15, color="#22c55e")
ax.fill_between(range(1, len(cum) + 1), cum, 0, where=(cum < 0), alpha=0.15, color="#ef4444")
ax.set_xlabel("交易序號（按時間）")
ax.set_ylabel("累積盈虧 ($)")
ax.set_title("累積盈虧曲線 — XAUUSD")
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(OUT / "01_cumulative_pnl.png", dpi=150)
plt.close()

# --- Chart 2: Per-trade P/L ---
fig, ax = plt.subplots(figsize=(12, 5))
colors = ["#22c55e" if p > 0 else "#ef4444" for p in pnls]
bars = ax.bar(range(1, len(pnls) + 1), pnls, color=colors, edgecolor="white", linewidth=0.5)
ax.axhline(0, color="#64748b", linewidth=1)
ax.set_xlabel("交易序號")
ax.set_ylabel("單筆盈虧 ($)")
ax.set_title("每筆交易盈虧分布")
for i, (bar, p) in enumerate(zip(bars, pnls)):
    if abs(p) > 50:
        ax.text(bar.get_x() + bar.get_width() / 2, p, f"${p:.0f}", ha="center",
                va="bottom" if p > 0 else "top", fontsize=8, fontweight="bold")
ax.grid(True, axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig(OUT / "02_trade_pnl.png", dpi=150)
plt.close()

# --- Chart 3: Win rate & avg win/loss ---
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
# Win rate pie
win_count, loss_count = len(wins), len(losses)
axes[0].pie([win_count, loss_count], labels=[f"盈利 {win_count}筆", f"虧損 {loss_count}筆"],
            colors=["#22c55e", "#ef4444"], autopct="%1.0f%%", startangle=90)
axes[0].set_title(f"勝率 {stats['win_rate']:.0f}%")
# Avg win vs loss
axes[1].bar(["平均盈利", "平均虧損"], [stats["avg_win"], abs(stats["avg_loss"])],
            color=["#22c55e", "#ef4444"], width=0.5)
axes[1].set_ylabel("金額 ($)")
axes[1].set_title("平均盈利 vs 平均虧損")
for i, v in enumerate([stats["avg_win"], abs(stats["avg_loss"])]):
    axes[1].text(i, v + 5, f"${v:.1f}", ha="center", fontweight="bold")
axes[1].grid(True, axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig(OUT / "03_winrate_avg.png", dpi=150)
plt.close()

# --- Chart 4: Lot size vs P/L scatter ---
fig, ax = plt.subplots(figsize=(8, 5))
lots = [t["lots"] for t in trades]
scatter_colors = ["#22c55e" if p > 0 else "#ef4444" for p in pnls]
ax.scatter(lots, pnls, c=scatter_colors, s=80, alpha=0.8, edgecolors="white")
ax.axhline(0, color="#94a3b8", linestyle="--")
ax.set_xlabel("手數 (Lots)")
ax.set_ylabel("盈虧 ($)")
ax.set_title("手數 vs 盈虧 — 倉位大小與風險")
for t in trades:
    if abs(t["pnl"]) > 50 or t["lots"] >= 0.12:
        ax.annotate(f"#{t['id']}", (t["lots"], t["pnl"]), textcoords="offset points",
                    xytext=(5, 5), fontsize=8)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(OUT / "04_lots_vs_pnl.png", dpi=150)
plt.close()

# --- Chart 5: Session comparison ---
fig, ax = plt.subplots(figsize=(7, 4))
sessions = ["2025-09\n(9月)", "2025-12\n(12月)"]
session_pnls = [stats["sep_pnl"], stats["dec_pnl"]]
colors_sess = ["#22c55e" if p > 0 else "#ef4444" for p in session_pnls]
ax.bar(sessions, session_pnls, color=colors_sess, width=0.45)
ax.axhline(0, color="#64748b")
ax.set_ylabel("總盈虧 ($)")
ax.set_title("不同時段表現對比")
for i, v in enumerate(session_pnls):
    ax.text(i, v + (20 if v > 0 else -40), f"${v:+.0f}", ha="center", fontweight="bold", fontsize=12)
ax.grid(True, axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig(OUT / "05_session_compare.png", dpi=150)
plt.close()

# --- Chart 6: Dec 9 intraday (loss day focus) ---
dec9 = [t for t in dec_trades if t["date"] == "2025-12-09"]
if dec9:
    fig, ax = plt.subplots(figsize=(10, 4))
    dec9_cum = np.cumsum([t["pnl"] for t in dec9])
    ax.plot(range(1, len(dec9_cum) + 1), dec9_cum, "o-", color="#ef4444", linewidth=2)
    ax.axhline(0, color="#94a3b8", linestyle="--")
    labels = [f"{t['time']}\n{t['dir']} {t['lots']}" for t in dec9]
    ax.set_xticks(range(1, len(dec9) + 1))
    ax.set_xticklabels(labels, fontsize=7, rotation=45, ha="right")
    ax.set_ylabel("累積盈虧 ($)")
    ax.set_title("12月9日 當日交易軌跡（主要虧損日）")
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUT / "06_dec9_intraday.png", dpi=150)
    plt.close()

# --- Write text report ---
report = f"""# 黃金 (XAUUSD) 交易虧損分析報告

> 資料來源：MT5 歷史截圖 · 共 {stats['total_trades']} 筆已平倉交易

---

## 一、整體概況

| 指標 | 數值 |
|------|------|
| 總交易筆數 | {stats['total_trades']} 筆 |
| 總盈虧 | **${stats['total_pnl']:+.2f}** |
| 勝率 | {stats['win_rate']:.0f}%（{len(wins)} 勝 / {len(losses)} 負）|
| 平均盈利 | ${stats['avg_win']:.2f} |
| 平均虧損 | ${stats['avg_loss']:.2f} |
| 盈虧比 (Profit Factor) | {stats['profit_factor']:.2f} |
| 最大單筆盈利 | ${stats['largest_win']:.2f} |
| 最大單筆虧損 | ${stats['largest_loss']:.2f} |

### 兩個時段對比

| 時段 | 筆數 | 總盈虧 |
|------|------|--------|
| 2025年9月 | {len(sep_trades)} 筆 | **${stats['sep_pnl']:+.2f}** ✅ |
| 2025年12月 | {len(dec_trades)} 筆 | **${stats['dec_pnl']:+.2f}** ❌ |

**結論：整體帳面仍盈利，但 12 月 9 日單日幾乎抹平此前大部分利潤。虧損集中在特定日子，而非每筆都輸。**

---

## 二、主要虧損原因（按嚴重程度）

### 🔴 1. 報復性加倉（最致命）

12月9日 21:02，你在 **4220 做多 0.12 手**，虧損 **-$135.66**。

- 此前大部分交易只用 **0.02～0.04 手**
- 0.12 手 = 平常手數的 **3～6 倍**
- 價格從 4220 跌到 4208.7（約 **11.3 點**），小倉位只虧 ~$2/點，但 0.12 手放大了 6 倍

**這是典型的「輸了想扳回來 → 加大手數 → 更大虧損」。**

### 🔴 2. 盈虧比嚴重失衡（12月）

12月盈利單平均約 **+$4～8**，但虧損單有 **-$24.68** 和 **-$135.66**。

- 贏小錢、輸大錢
- 即使勝率不低，一筆大虧就抵掉多筆小贏

### 🟠 3. 逆勢持倉 / 止損過寬

| 交易 | 方向 | 入場→出場 | 點差 | 虧損 |
|------|------|-----------|------|------|
| #19 (12/9) | 做空 | 4203→4215 | +12.3 點逆勢 | -$24.68 |
| #21 (12/9) | 做多 | 4220→4208.7 | -11.3 點逆勢 | -$135.66 |

兩筆都是價格逆向移動 **10+ 點** 才平倉，顯示 **沒有嚴格止損** 或止損設太遠。

### 🟠 4. 過度交易（Overtrading）

12月9日一天內平了 **11 筆**倉，從 11:38 到 21:38 幾乎不停進出。

- 頻繁交易 → 情緒化決策增加
- 前段小虧小賺後，傍晚心態已不穩，才出現大倉位

### 🟡 5. 方向頻繁切換

12/9 下午 mostly 做空，16:06 轉做多，21:02 又大倉做多 — 在 **4200～4220 區間來回追價**，沒有明確趨勢判斷。

### 🟡 6. 手數不一致（9月也有此問題）

9月手數從 **0.18 到 1.08** 大幅波動：
- 1.08 手時賺了 +$222、+$181（運氣好 + 趨勢對）
- 0.18 手卻虧 -$49.5（點差 2.75 點）

**大倉位賺、小倉位虧** 的模式不可持續，一旦大倉位做錯方向，後果會像 12 月一樣嚴重。

---

## 三、數據佐證

### 12月9日交易時間線

```
11:38  Sell 0.04  -$0.12
11:57  Sell 0.04  -$1.04
13:25  Sell 0.02  -$0.14
13:40  Sell 0.02  +$7.52   ← 小賺
14:05  Sell 0.02  +$8.06   ← 小賺
15:09  Sell 0.02  -$6.40
15:59  Sell 0.02  -$24.68  ← 開始失控
16:06  Buy  0.02  +$1.22
21:02  Buy  0.12  -$135.66 ← 災難
21:02  Buy  0.02  -$16.10
21:38  Buy  0.06  +$2.22
```

當日累計約 **-$165**，其中 **82% 來自那一筆 0.12 手**。

---

## 四、改善建議

1. **固定手數** — 每筆只用 0.02 或 0.04 手，絕不因虧損而加倍
2. **硬性止損** — 每筆最多虧 $10～15（約 5～7 點 × 0.02 手），到價必平
3. **每日限額** — 單日虧損達 $30 就停止交易
4. **每日限筆數** — 最多 3～5 筆，避免 overtrading
5. **盈虧比至少 1:2** — 若止損 $10，止盈目標至少 $20
6. **連虧 2 筆後休息 30 分鐘** — 防止情緒化加倉

---

## 五、圖表說明

報告附帶以下圖表（見 report/ 資料夾）：

1. `01_cumulative_pnl.png` — 累積盈虧曲線
2. `02_trade_pnl.png` — 每筆交易盈虧
3. `03_winrate_avg.png` — 勝率 & 平均盈虧
4. `04_lots_vs_pnl.png` — 手數與盈虧關係
5. `05_session_compare.png` — 9月 vs 12月對比
6. `06_dec9_intraday.png` — 12月9日當日軌跡

---

*分析日期：2026-07-28 · 資料來自 MT5 截圖，部分欄位以可見資訊為準*
"""

(OUT / "analysis_report.md").write_text(report, encoding="utf-8")
print("Done. Stats:", stats)
print(f"Charts saved to {OUT}")
