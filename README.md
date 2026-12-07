# pairwise-wizard-draft-resume

## 领域

应用开发

## 主题

多步表单向导与草稿恢复

## 说明

进度按步骤、附件按续期、离开按拦截。

## 目录

- `web/__init__.py`
- `web/wizard.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_wizard.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
