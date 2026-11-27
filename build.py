# -*- coding: utf-8 -*-
"""把 F:\视频\样片库\广告 的成片转码成网页可播 mp4，并抽封面。
用法：py build.py            # 全部
      py build.py --only 03  # 只做编号 03
"""
import os, sys, json, subprocess, io

SRC = r"F:\视频\样片库\广告"
ROOT = os.path.dirname(os.path.abspath(__file__))
VID = os.path.join(ROOT, "assets", "videos")
COV = os.path.join(ROOT, "assets", "covers")
FF = r"C:\Users\玄黄\AppData\Local\hermes\tools\ffmpeg-9.0.1-win32-x64\bin"

# slug, 源文件名, 标题, 品类, 描述, 封面时间点(0-1)
CASES = [
 ("g01", "creative4_差一步_着火成片_v3.mp4", "差一步 · 解谜手游", "游戏买量", "真人场景 + 关卡演示，一条把玩法讲清楚的买量素材", .35),
 ("g02", "拆弹_成片v3_推近版_55s_无字幕.mp4", "拆弹 · 战术剧情", "游戏买量", "战术小队 + 引信倒计时，用剧情张力带出核心玩法", .45),
 ("g03", "倒水挑战_开场IQ160_31s总片.mp4", "倒水挑战 · 关卡演绎", "游戏买量", "前 3 秒抛出“IQ160”钩子，真人反应接关卡解谜", .4),
 ("g04", "颜色球.mp4", "颜色球 · 关卡演绎", "游戏买量", "手持特写 + 情侣玩手机的日常场景，软性带入解谜玩法", .5),
 ("car01", "保时捷911.mp4", "保时捷 911", "汽车 · 品牌", "纯 CG 车体光影，无台词、靠镜头质感说话", .4),
 ("car02", "法拉利.mp4", "法拉利", "汽车 · 品牌", "低机位扫过车身线条，暖调夜景氛围", .4),
 ("car03", "兰博基尼.mp4", "兰博基尼", "汽车 · 品牌", "橙黑撞色的硬朗造型，全片 10 秒完成记忆点", .35),
 ("car04", "苹果耳机air广告.mp4", "AirPods", "汽车 · 品牌", "人物走位与产品特写交替，30 秒清透质感", .4),
 ("car05", "VidMuse — 面向 Suno、Udio 和 Spotify 艺人的 AI 音乐视频 Agent.mp4", "Sand.ai", "汽车 · 品牌", "AI 音乐视频 Agent 的产品短片，街区青年调性", (.66,0)),
 ("uc01", "懂车帝1.mp4", "懂车帝 · 车况讲解 01", "二手车 · 车况", "销售出镜 + 逐项点检，把车况讲成可信任的内容", .4),
 ("uc02", "懂车帝2.mp4", "懂车帝 · 车况讲解 02", "二手车 · 车况", "一口价开场，ABC 柱与漆面逐条核验", .4),
 ("uc03", "懂车帝3.mp4", "懂车帝 · 车况讲解 03", "二手车 · 车况", "非泡水、非火烧、非调表，三点打消顾虑", .4),
 ("uc04", "懂车帝4.mp4", "懂车帝 · 车况讲解 04", "二手车 · 车况", "竖屏式讲解节奏，适合信息流投放", .4),
 ("uc05", "懂车帝车源24127895.mp4", "懂车帝 · 车源专场", "二手车 · 车况", "单车源单条片，车况细节一镜到底", .4),
 ("shop01", "短靴.mp4", "短靴", "电商 · 带货", "10 秒快剪，卖点集中在穿着形态与质感", .5),
 ("shop02", "拖鞋.mp4", "拖鞋", "电商 · 带货", "轻喜剧节奏的 10 秒素材，直接可投信息流", (.82,.12)),
 ("shop03", "长筒靴.mp4", "长筒靴", "电商 · 带货", "街拍式运镜，突出靴型与搭配", .45),
 ("shop04", "螺蛳粉抢购.mp4", "好欢螺 · 螺蛳粉", "电商 · 带货", "吃播达人 + 抢购氛围，30 秒完成从馋到下单", .45),
 ("story01", "疯狂水世界_淡水霸权_40s完整版_v2.mp4", "疯狂水世界", "剧情 · 短片", "架空世界观 + 水权争夺，40 秒讲完一个冲突", .5),
 ("story02", "古代为什么没有人抢会试举人.mp4", "会试举人", "剧情 · 短片", "91 秒古装知识型短片，全片 AI 生成", (.52,0)),
 ("story03", "拉花_预览v0_原生音_55s.mp4", "拉花", "剧情 · 短片", "一杯拉花牵出的关系变化，原生音与现场感", .5),
 ("story04", "三兔猪肉脯-巴黎疑云.mp4", "三兔猪肉脯 · 巴黎疑云", "剧情 · 短片", "悬疑外壳的产品短剧，反转落在产品上", .5),
 ("story05", "三兔猪肉脯-出轨风云.mp4", "三兔猪肉脯 · 出轨风云", "剧情 · 短片", "强冲突开场，75 秒走到撕破脸再翻真相", (.52,.12)),
 ("story06", "三兔猪肉脯-配料表.mp4", "三兔猪肉脯 · 配料表", "剧情 · 短片", "从家庭争执切进配料表，把卖点藏进剧情", .5),
 ("story07", "三兔猪肉脯-婆媳矛盾.mp4", "三兔猪肉脯 · 婆媳矛盾", "剧情 · 短片", "婆媳关系做钩子，产品只做情感纽带", .5),
]

def probe(f):
    o = subprocess.run([os.path.join(FF,"ffprobe.exe"),"-v","error","-select_streams","v:0",
                        "-show_entries","stream=width,height","-show_entries","format=duration",
                        "-of","json", f], capture_output=True, text=True).stdout
    j = json.loads(o)
    st = j["streams"][0]
    return st["width"], st["height"], float(j["format"]["duration"])

def main():
    only = None
    if "--only" in sys.argv:
        only = sys.argv[sys.argv.index("--only")+1]
    os.makedirs(VID, exist_ok=True); os.makedirs(COV, exist_ok=True)
    index = []
    for slug, fn, title, cat, desc, at in CASES:
        if only and only not in slug: continue
        src = os.path.join(SRC, fn)
        if not os.path.exists(src):
            print("MISS", fn); continue
        w, h, dur = probe(src)
        portrait = h > w
        out = os.path.join(VID, slug + ".mp4")
        vf = "scale=-2:'min(960,ih)'" if portrait else "scale='min(1280,iw)':-2"
        if not os.path.exists(out) or os.path.getsize(out) < 200000:
            cmd = [os.path.join(FF,"ffmpeg.exe"), "-v","error","-y","-i",src,
                   "-vf", vf + ",fps=fps=min(25\\,source_fps)",
                   "-c:v","libx264","-crf","30","-preset","veryfast","-profile:v","high",
                   "-c:a","aac","-b:a","64k","-ac","2",
                   "-movflags","+faststart", out]
            subprocess.run(cmd, check=False)
        # 封面：抽帧 + 居中裁 16:9
        at_i, oy = (at if isinstance(at, tuple) else (at, 0))
        ts = max(0.5, dur * at_i)
        cov = os.path.join(COV, slug + ".jpg")
        subprocess.run([os.path.join(FF,"ffmpeg.exe"), "-v","error","-y","-ss",f"{ts:.2f}","-i",src,
                        "-frames:v","1",
                        "-vf",f"crop=iw:ih*9/16:0:(ih-ih*9/16)*{oy},scale=1280:-2",
                        "-q:v","3", cov], check=False)
        size = os.path.getsize(out)/1048576 if os.path.exists(out) else 0
        print(f"{slug:8s} {title[:22]:24s} {w}x{h} {dur:5.1f}s -> {size:5.1f}MB")
        index.append(dict(id=slug, title=title, cat=cat, desc=desc,
                          w=w, h=h, dur=round(dur,1), portrait=portrait,
                          file=f"assets/videos/{slug}.mp4", cover=f"assets/covers/{slug}.jpg"))
    if not only:
        with io.open(os.path.join(ROOT,"cases.json"),"w",encoding="utf-8") as f:
            json.dump(index, f, ensure_ascii=False, indent=1)
        total = sum(os.path.getsize(os.path.join(VID,d["id"]+".mp4"))
                    for d in index if os.path.exists(os.path.join(VID,d["id"]+".mp4")))/1048576
        print(f"\n共 {len(index)} 条，视频合计 {total:.0f} MB")

if __name__ == "__main__":
    main()
