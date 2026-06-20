# Design — mini-jinja

## ADR-1: 正则分词器
**决策**: 用 re.split() 将模板拆分为 token 流。简单、够用。
**备选**: 状态机——更精确但代码量翻倍。

## ADR-2: 递归渲染
**决策**: render() 递归处理嵌套 if/for。天然支持嵌套。
**备选**: 迭代栈——更快但实现复杂。

## ADR-3: 单模块
```
src/mini_jinja/
  __init__.py
  __main__.py   # CLI: python -m mini_jinja template.txt --context '{"name":"World"}'
  engine.py     # tokenize + render + filters
```
