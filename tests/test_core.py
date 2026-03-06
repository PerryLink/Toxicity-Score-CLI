"""测试核心模型功能"""

import pytest
from toxicity_score_cli.core import ToxicityScorer


@pytest.fixture
def scorer():
    """创建评分器实例"""
    return ToxicityScorer(model_name="unitary/toxic-bert", use_quantization=False)


def test_scorer_initialization():
    """测试评分器初始化"""
    scorer = ToxicityScorer()
    assert scorer.model_name == "unitary/toxic-bert"
    assert scorer.use_quantization is True
    assert scorer.model is None
    assert scorer.tokenizer is None


@pytest.mark.slow
def test_score_single_text(scorer):
    """测试单文本评分"""
    scorer.load_model()
    score = scorer.score("Hello world")
    assert 0.0 <= score <= 1.0


@pytest.mark.slow
def test_score_batch(scorer):
    """测试批量评分"""
    scorer.load_model()
    texts = ["Hello", "You are stupid", "Nice day"]
    scores = scorer.score_batch(texts)
    assert len(scores) == 3
    assert all(0.0 <= s <= 1.0 for s in scores)
