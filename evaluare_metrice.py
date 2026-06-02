from nltk.translate.bleu_score import sentence_bleu, SmoothingFunction
import evaluate
from transformers import GPT2LMHeadModel, GPT2TokenizerFast
import torch

def bleu_score(hypothesis: str, references: list[str]) -> float:
    tokenized_hypothesis = hypothesis.split()
    tokenized_references = [ref.split() for ref in references]
    smoothing = SmoothingFunction().method1
    return sentence_bleu(tokenized_references, tokenized_hypothesis, smoothing_function=smoothing)

def sari_score(source: str, hypothesis: str, references: list[str]) -> float:
    sari = evaluate.load("sari")
    result = sari.compute(
        sources=[source],
        predictions=[hypothesis],
        references=[[ref for ref in references]]
    )
    return result["sari"]

def perplexity_score(text: str, model_name: str = "gpt2") -> float:
    tokenizer = GPT2TokenizerFast.from_pretrained(model_name)
    model = GPT2LMHeadModel.from_pretrained(model_name)
    model.eval()

    encodings = tokenizer(text, return_tensors="pt")
    input_ids = encodings.input_ids

    with torch.no_grad():
        outputs = model(input_ids, labels=input_ids)
        loss = outputs.loss

    return torch.exp(loss).item()

if __name__ == "__main__":
    source    = "The cat sat on the mat"
    hypothesis = "The cat is sitting on the mat"
    references = ["The cat is on the mat", "A cat sat on the mat"]

    print(f"BLEU:        {bleu_score(hypothesis, references):.4f}")
    print(f"SARI:        {sari_score(source, hypothesis, references):.4f}")
    print(f"Perplexity:  {perplexity_score(hypothesis):.4f}")