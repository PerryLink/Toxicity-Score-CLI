"""核心模型处理模块"""

from pathlib import Path
from typing import List, Optional
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification


class ToxicityScorer:
    """毒性评分器"""

    def __init__(
        self,
        model_name: str = "unitary/toxic-bert",
        use_quantization: bool = True,
        cache_dir: Optional[Path] = None
    ):
        self.model_name = model_name
        self.use_quantization = use_quantization
        self.cache_dir = cache_dir
        self.model = None
        self.tokenizer = None

    def load_model(self) -> None:
        """加载模型和分词器"""
        from .utils import get_model_cache_path

        if self.cache_dir is None:
            self.cache_dir = get_model_cache_path(self.model_name)

        self.tokenizer = AutoTokenizer.from_pretrained(
            self.model_name,
            cache_dir=str(self.cache_dir)
        )
        self.model = AutoModelForSequenceClassification.from_pretrained(
            self.model_name,
            cache_dir=str(self.cache_dir)
        )

        if self.use_quantization:
            self.model = self.quantize_model(self.model)

        self.model.eval()

    def score(self, text: str) -> float:
        """返回单个文本的毒性分数 (0.0-1.0)"""
        if self.model is None or self.tokenizer is None:
            self.load_model()

        inputs = self.tokenizer(
            text,
            return_tensors="pt",
            truncation=True,
            max_length=512,
            padding=True
        )

        with torch.no_grad():
            outputs = self.model(**inputs)
            probs = torch.softmax(outputs.logits, dim=-1)
            toxic_score = probs[0][1].item()

        return toxic_score

    def score_batch(self, texts: List[str]) -> List[float]:
        """批量处理多个文本"""
        if self.model is None or self.tokenizer is None:
            self.load_model()

        inputs = self.tokenizer(
            texts,
            return_tensors="pt",
            truncation=True,
            max_length=512,
            padding=True
        )

        with torch.no_grad():
            outputs = self.model(**inputs)
            probs = torch.softmax(outputs.logits, dim=-1)
            toxic_scores = probs[:, 1].tolist()

        return toxic_scores

    @staticmethod
    def quantize_model(model) -> torch.nn.Module:
        """应用动态量化减少模型大小"""
        quantized_model = torch.quantization.quantize_dynamic(
            model,
            {torch.nn.Linear},
            dtype=torch.qint8
        )
        return quantized_model
