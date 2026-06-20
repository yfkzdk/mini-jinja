# mini-jinja — 形式化规格

## Step 0a: 外部需求
**来源**: Jinja2 模板语法 (jinja.palletsprojects.com)——行业标准，非自编

## 目标
实现一个 Jinja2 兼容的模板引擎子集。给定模板字符串 + 上下文 dict → 输出渲染后的字符串。

## 边界
**范围内**: `{{ var }}` 变量替换, `{% if x %}` 条件块, `{% for item in list %}` 循环块, `{{ var | upper/lower }}` 基本过滤器
**范围外**: 模板继承/宏/自定义过滤器/autoescape

## 数据模型
```
Token: TEXT/VAR/BLOCK_IF/BLOCK_ENDIF/BLOCK_FOR/BLOCK_ENDFOR
Template: tokens[]
Context: dict
```

## 测试场景
T1: 纯文本 → 原样输出
T2: `{{ name }}` → 替换为 context["name"]
T3: `{% if x %}` → x 为 truthy 输出块内容
T4: `{% for item in items %}` → 遍历列表
T5: `{{ name | upper }}` → 转大写
T6: 未定义变量 → KeyError
T7: 嵌套 if/for → 正确渲染

## 预计 ~400 行
