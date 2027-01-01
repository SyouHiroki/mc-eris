# MC-ERIS · iOS 动态锁屏壁纸

![预览](preview.gif)

基于 [tendies-builder](https://github.com/DdRusher/tendies-builder) 用 Python 构建的 `.tendies` 动态壁纸。


## 支持的系统

**壁纸文件格式**：`.tendies`（iOS PosterBoard 动态壁纸容器）。

## 安装壁纸

`.tendies` 不是普通图片，无法通过“设置 → 墙纸”直接选用。需要用兼容工具写入 PosterBoard，之后才能在壁纸图库中看到它。


## 从源码构建

### 环境要求

- Python 3.9+
- `tendies-builder`
- `pillow`（预览功能需要）
- `numpy`（预览功能需要）

### 安装依赖

```bash
pip install git+https://github.com/DdRusher/tendies-builder
pip install pillow numpy
```

### 生成壁纸
```bash
python main.py
```
运行后生成 mc_eris.tendies。
