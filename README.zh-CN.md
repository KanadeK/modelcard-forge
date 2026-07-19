# ModelCard Forge

**v0.1.0**：根据真实实验指标、数据集清单、混淆矩阵与版本证据生成可审计模型卡。

它不是空白模板：每条输出结论都标注输入路径与 SHA-256；缺失证据明确显示为“未知/未验证”；离线一次生成 Markdown、HTML 与 Hugging Face README 片段。

```bash
python -m pip install -e '.[dev]'
modelcard-forge generate examples/complete -o output
```

项目不训练模型，不会凭空下公平性或安全性结论，也不会上传输入数据。完整与缺失偏差证据的合成样例均在 `examples/`。执行 `make verify` 可运行静态检查、类型检查、测试、覆盖率与构建；架构、隐私边界、竞品抽样和发布流程见 `docs/`。
