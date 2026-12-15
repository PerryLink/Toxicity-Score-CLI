"""CLI 接口模块"""

from pathlib import Path
from typing import Optional
import typer
from rich.console import Console
from rich.markup import escape

from .core import ToxicityScorer
from .visualizer import GaugeVisualizer
from .utils import read_texts_from_file, get_cache_dir

app = typer.Typer(name="toxicity-score-cli", help="本地文本毒性检测 CLI 工具")
console = Console()


@app.command()
def score(
    text: Optional[str] = typer.Argument(None, help="要检测的文本"),
    file: Optional[Path] = typer.Option(None, "--file", "-f", help="包含文本的文件（每行一个）"),
    batch: bool = typer.Option(False, "--batch", "-b", help="批量模式（表格输出）"),
    model: str = typer.Option("unitary/toxic-bert", "--model", "-m", help="使用的模型"),
    no_animation: bool = typer.Option(
        False, "--no-animation", help="禁用加载/处理进度指示（适合脚本）"
    )
):
    """检测文本的毒性分数"""

    # 输入验证
    if not text and not file:
        text = typer.prompt("请输入要检测的文本")

    if file and not file.exists():
        console.print(f"[red]错误: 文件不存在: {escape(str(file))}[/red]")
        raise typer.Exit(1)

    # 初始化评分器
    if no_animation:
        scorer = ToxicityScorer(model_name=model)
        scorer.load_model()
    else:
        with console.status("[bold green]正在加载模型..."):
            scorer = ToxicityScorer(model_name=model)
            scorer.load_model()

    # 单文本模式
    if text:
        score_value = scorer.score(text)
        panel = GaugeVisualizer.create_gauge(score_value, text)
        console.print(panel)

    # 文件模式
    elif file:
        texts = read_texts_from_file(file)

        if not texts:
            console.print("[yellow]警告: 文件为空[/yellow]")
            raise typer.Exit(0)

        if no_animation:
            scores = scorer.score_batch(texts)
        else:
            with console.status(f"[bold green]正在处理 {len(texts)} 条文本..."):
                scores = scorer.score_batch(texts)

        if batch:
            results = list(zip(texts, scores))
            table = GaugeVisualizer.create_table(results)
            console.print(table)
        else:
            for text_item, score_value in zip(texts, scores):
                panel = GaugeVisualizer.create_gauge(score_value, text_item)
                console.print(panel)
                console.print()


@app.command()
def download(
    model: str = typer.Option("unitary/toxic-bert", "--model", "-m", help="要下载的模型")
):
    """预下载模型"""
    console.print(f"[bold green]正在下载模型: {escape(model)}[/bold green]")

    with console.status("[bold green]下载中..."):
        scorer = ToxicityScorer(model_name=model)
        scorer.load_model()

    console.print("[bold green]✓ 模型下载完成[/bold green]")


@app.command()
def info():
    """显示缓存信息"""
    cache_dir = get_cache_dir()

    console.print(f"[bold]缓存目录:[/bold] {escape(str(cache_dir))}")

    if cache_dir.exists():
        models_dir = cache_dir / "models"
        if models_dir.exists():
            models = list(models_dir.iterdir())
            console.print(f"\n[bold]已缓存的模型:[/bold] {len(models)}")
            for model_path in models:
                console.print(f"  - {escape(model_path.name)}")
        else:
            console.print("\n[yellow]暂无缓存的模型[/yellow]")
    else:
        console.print("\n[yellow]缓存目录不存在[/yellow]")


def main():
    """主入口函数"""
    app()


if __name__ == "__main__":
    main()
