<img src="docs/project-cover.png" width="100%" alt="回声矩阵 · Attention Echo">

**对照 BERT Tiny 两层自注意力矩阵，观察同一组词元在不同层中的注意力分布。**

[inference.py](inference.py) 读取预训练权重，用 NumPy 和 SciPy 实现前向传播，保留每层两个注意力头的权重矩阵。[render.py](render.py) 对两个头取平均，用相同的词元顺序绘制两张图。Android 桌面组件负责切换预先生成的图像，无需在手机上运行模型。

![回声矩阵预览](preview.png)

 > 当最后一个人类的声音沉寂，我们造出的机器还会记得我们吗？

输入是这句话的英文版本。左右两张图分别对应 [Google BERT Tiny](https://huggingface.co/google/bert_uncased_L-2_H-128_A-2) 的第一层和第二层。点按 Android 组件即可切换，设备只加载预渲染图片，无需下载模型。

## 怎样读图

从十二点方向顺时针，19 个节点对应下面的词元。金色是人为标出的 `human`、`machines` 和 `remember`。

```text
[CLS] when the last human voice falls silent , will the machines we build still remember us ? [SEP]
```

每层先平均两个注意力头，隐藏自环和小于 0.005 的权重，再用亮度与线宽表示强度。内侧短线表示收到的注意力总量。图中没有方向箭头，无法据此判断模型的意图或因果关系。

## 复现实验

```sh
python -m pip install -r requirements.txt
python fetch.py
python inference.py
python render.py
```

`fetch.py` 固定模型版本，只取配置、词表和 safetensors 权重。`render.py` 默认使用 Windows 的 Consolas Bold，其他系统需替换字体路径。更换句子时需先分好 WordPiece 词元，并同步修改高亮索引。

额外安装 `torch` 和 `transformers` 后运行 `python validate.py`。对照 BertModel 的逐头注意力矩阵，本次最大绝对误差约为 `1.21e-6`，测试阈值为 `1e-4`。模型权重不包含在仓库中。

## Android 构建

使用 JDK 17、Android SDK 35、Gradle 8.9，在仓库根目录运行 `gradle assembleDebug`。项目使用 Android Gradle Plugin 8.7.3，不含 Gradle Wrapper 和发布签名。调试包位于 `build/outputs/apk/debug/`。 安装后从桌面的小组件列表添加，应用没有单独的启动页。

---

[黄震阳 · Walden](https://huangzhenyang.cn/)　·　[更多项目](https://github.com/pythonwalden)

此仓库未附开源许可证。商业使用或再分发请先联系作者取得授权。
