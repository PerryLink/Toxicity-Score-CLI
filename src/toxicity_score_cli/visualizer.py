"""可视化组件模块"""

from typing import List, Tuple
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markup import escape


class GaugeVisualizer:
    """盖革计数器风格的可视化器"""

    @staticmethod
    def get_color(score: float) -> str:
        """分数映射到颜色"""
        if score < 0.3:
            return "green"
        elif score < 0.5:
            return "yellow"
        elif score < 0.7:
            return "orange1"
        else:
            return "red"

    @staticmethod
    def get_status(score: float) -> str:
        """获取状态标签"""
        if score < 0.3:
            return "✓ SAFE"
        elif score < 0.5:
            return "⚠ CAUTION"
        elif score < 0.7:
            return "⚠⚠ WARNING"
        else:
            return "☢ DANGER"

    @staticmethod
    def create_gauge(score: float, text: str) -> Panel:
        """创建盖革计数器风格的面板"""
        color = GaugeVisualizer.get_color(score)
        status = GaugeVisualizer.get_status(score)

        # 创建进度条
        bar_length = 20
        filled = int(score * bar_length)
        bar = "█" * filled + "░" * (bar_length - filled)

        display_text = escape(text[:100] + ("..." if len(text) > 100 else ""))

        content = f"""[{color}]{bar}[/{color}]

分数: [{color}]{score:.3f}[/{color}]
状态: [{color}]{status}[/{color}]

文本: {display_text}"""

        return Panel(
            content,
            title="[bold]毒性检测结果[/bold]",
            border_style=color
        )

    @staticmethod
    def create_table(results: List[Tuple[str, float]]) -> Table:
        """批量结果的表格展示"""
        table = Table(title="批量毒性检测结果")
        table.add_column("文本", style="cyan", no_wrap=False)
        table.add_column("分数", justify="right", style="magenta")
        table.add_column("状态", justify="center")

        for text, score in results:
            color = GaugeVisualizer.get_color(score)
            status = GaugeVisualizer.get_status(score)
            display_text = text[:50] + "..." if len(text) > 50 else text
            table.add_row(
                escape(display_text),
                f"[{color}]{score:.3f}[/{color}]",
                f"[{color}]{status}[/{color}]"
            )

        return table
