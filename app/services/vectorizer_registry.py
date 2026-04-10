from typing import Callable, Dict
from sentence_transformers import SentenceTransformer

VECTORIZER_REGISTRY: Dict[str, Callable] 

def register_vectorizer(name):
    def wrapper(fn):
        VECTORIZER_REGISTRY[name] = fn
        return fn
    return wrapper


@register_vectorizer("tfidf")
def tfidf_vectorizer(texts, strategy):
    ...

@register_vectorizer("sentence_transformer")
def sentence_transformer_vectorizer(texts, strategy):
    model = SentenceTransformer(strategy.model_name)
    return model.encode(texts)