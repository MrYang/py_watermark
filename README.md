# PyWatermark

一个基于OpenCV和小波变换的图像水印库，支持uint32数字的嵌入与提取，采用QIM量化方法提高鲁棒性。

## 功能特点
- ✅ 支持uint32数字水印的嵌入与提取
- ✅ 基于小波变换的频域水印算法
- ✅ QIM量化提高抗干扰能力
- ✅ Reed-Solomon纠错编码增强可靠性
- ✅ 轻量级设计，易于集成

## 安装方法

### 从源码安装
```bash
# 安装依赖
pip install -r requirements.txt

# 安装包
pip install .
```

## 快速开始

```python
from py_watermark import embed, extract

# 嵌入水印
embed(
    input_path="original.jpg",
    output_path="watermarked.jpg",
    watermark_num=123456789
)

# 提取水印
extracted_num = extract(
    input_path="watermarked.jpg"
)

print(f"提取到的水印: {extracted_num}")
```

## 目录结构
```
py-watermark/
├── py_watermark/        # 核心代码
│   ├── __init__.py      # 包初始化
│   └── core.py          # 水印算法实现
├── examples/            # 示例代码
│   └── demo.py          # 演示程序
├── tests/               # 单元测试
│   └── test_watermark.py # 功能测试
├── docs/                # 文档
├── pyproject.toml       # 项目配置
└── README.md            # 说明文档
```

## 许可证
本项目采用MIT许可证 - 详见LICENSE文件


## 问题反馈
如有任何问题或建议，请在GitHub Issues中提交。