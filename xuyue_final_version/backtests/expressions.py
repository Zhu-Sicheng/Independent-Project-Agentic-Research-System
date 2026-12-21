"""Use the Agent 3 compiler for backtests and bounded window substitutions."""

import ast
from dataclasses import dataclass


@dataclass
class FactorSpec:
    expression: str
    compiler: object
    fields: dict
    allowed_fields: list[str] | None = None
    kind: str = "expression"

    def compile(self, expression=None):
        return self.compiler.compile(expression or self.expression, self.fields, self.allowed_fields)

    def _window_nodes(self, tree):
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name):
                continue
            operator = self.compiler.registry.enabled.get(node.func.id)
            if operator:
                _, args = self.compiler.registry.bind(node)
                yield args[1], operator.minimum_window

    def windows(self):
        tree = self.compile().tree
        return tuple(ast.literal_eval(node) for node, _ in self._window_nodes(tree))

    def with_windows(self, windows):
        if not windows:
            return self.expression
        tree = self.compile().tree
        nodes = list(self._window_nodes(tree))
        if len(nodes) != len(windows):
            raise ValueError("Window count differs from the validated expression")
        replacements = {}
        for (node, minimum), value in zip(nodes, windows):
            if value < minimum:
                raise ValueError(f"Window must be at least {minimum}")
            replacements[id(node)] = ast.Constant(value=int(value))

        class ReplaceWindows(ast.NodeTransformer):
            def visit(self, node):
                replacement = replacements.get(id(node))
                return replacement if replacement is not None else super().visit(node)

        return ast.unparse(ReplaceWindows().visit(tree))

    def evaluate(self, panel, windows=()):
        compiled = self.compile(self.with_windows(windows))
        raw = compiled.evaluate(panel.fields)
        for name in compiled.info.fields:
            raw = raw.where(panel.field(name).notna())
        return raw

    def to_dict(self):
        return {"kind": self.kind, "expression": self.expression}
