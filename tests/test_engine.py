"""Tests for mini-jinja template engine."""

from mini_jinja.engine import tokenize, render


class TestTokenize:
    def test_plain_text(self):
        tokens = tokenize("Hello World")
        assert len(tokens) == 1
        assert tokens[0][0] == "TEXT"

    def test_variable(self):
        tokens = tokenize("Hello {{ name }}!")
        assert len(tokens) == 3
        assert tokens[1][0] == "VAR"

    def test_if_block(self):
        tokens = tokenize("{% if x %}yes{% endif %}")
        assert any(t[0] == "BLOCK_IF" for t in tokens)
        assert any(t[0] == "BLOCK_ENDIF" for t in tokens)

    def test_for_block(self):
        tokens = tokenize("{% for item in items %}{{ item }}{% endfor %}")
        assert any(t[0] == "BLOCK_FOR" for t in tokens)

    def test_empty(self):
        assert tokenize("") == []


class TestRender:
    def test_plain_text(self):
        assert render("Hello", {}) == "Hello"

    def test_variable(self):
        assert render("{{ name }}", {"name": "World"}) == "World"

    def test_if_true(self):
        result = render("{% if x %}yes{% endif %}", {"x": True})
        assert result.strip() == "yes"

    def test_if_false(self):
        result = render("{% if x %}yes{% endif %}", {"x": False})
        assert result.strip() == ""

    def test_for_loop(self):
        result = render("{% for i in items %}{{ i }},{% endfor %}", {"items": [1, 2, 3]})
        assert "1,2,3" in result

    def test_undefined_variable(self):
        import pytest
        with pytest.raises(KeyError):
            render("{{ missing }}", {})

    def test_nested(self):
        tpl = "{% if show %}{% for i in items %}{{ i }}{% endfor %}{% endif %}"
        result = render(tpl, {"show": True, "items": ["a", "b"]})
        assert "ab" in result
