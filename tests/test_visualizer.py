"""可视化组件测试"""

import io

from rich.console import Console

from toxicity_score_cli.visualizer import GaugeVisualizer


def test_warning_color_is_valid_rich_color():
    """0.5-0.7 区间的颜色必须是 Rich 可识别的颜色名。"""
    assert GaugeVisualizer.get_color(0.6) == "orange1"
    assert GaugeVisualizer.get_color(0.1) == "green"
    assert GaugeVisualizer.get_color(0.4) == "yellow"
    assert GaugeVisualizer.get_color(0.8) == "red"


def test_warning_gauge_renders_without_error():
    """WARNING 分数段的面板应能正常渲染。"""
    console = Console(file=io.StringIO(), force_terminal=False)
    panel = GaugeVisualizer.create_gauge(0.6, "hello")
    console.print(panel)
    output = console.file.getvalue()
    assert "0.600" in output
    assert "hello" in output


def test_user_text_markup_is_escaped():
    """含 Rich 标记的待检测文本不应导致面板或表格渲染崩溃。"""
    console = Console(file=io.StringIO(), force_terminal=False)
    console.print(GaugeVisualizer.create_gauge(0.6, "正常[/red]文本"))
    console.print(GaugeVisualizer.create_table([("正常[/red]文本", 0.6)]))
    output = console.file.getvalue()
    assert "正常[/red]文本" in output
