from haystack.tools import Tool, Toolset


def make_tool(name: str) -> Tool:
    return Tool(
        name=name,
        description=f"{name} tool",
        parameters={"type": "object", "properties": {}},
        function=lambda: f"{name} result",
    )


class LazyToolset(Toolset):
    def __init__(self) -> None:
        super().__init__([])
        self.warmups = 0

    def warm_up(self) -> None:
        if self._is_warmed_up:
            return

        self.warmups += 1
        self.tools.append(make_tool("lazy"))
        self._is_warmed_up = True


lazy = LazyToolset()
parent = Toolset()

parent.add(lazy)
parent.warm_up()

print({
    "lazy_warmups": lazy.warmups,
    "parent_tools": [tool.name for tool in parent],
})