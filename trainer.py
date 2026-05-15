import json
import numpy as np
import torch
from datasets import load_dataset
from transformers import (
    Seq2SeqTrainer,
    Seq2SeqTrainingArguments,
    T5ForConditionalGeneration,
    T5Tokenizer,
)
import os
os.environ["HF_TOKEN"] = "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"

def import_from_dataset(datasetName, targetMinScenes=4, targetMaxScenes=8, pickSamples=5000):
    dataset = load_dataset(datasetName, "default", split="train", streaming=True)
    filteredData = []
    checked = 0
    used = 0
    for entry in dataset:
        steps = [s.strip() for s in entry["RESPONSE"].split("\n") if s.strip()]
        checked += 1
        if targetMinScenes <= len(steps) <= targetMaxScenes:
            formattedScenes = []
            for index, textLoad in enumerate(steps):
                preformattedStep = textLoad.replace("\x0b", "").strip()
                formattedScenes.append(f"Scene {index+1}:{preformattedStep}")
            targetText = " ###".join(formattedScenes)
            inputText = (f"segment and script: {entry['INSTRUCTION']} . {entry['RESPONSE']}")
            filteredData.append({"input": inputText, "target": targetText})
            used += 1
            if len(filteredData) >= pickSamples:
                break
    print(f"Checked {checked} entries but used {used}")
    return filteredData


def validate_or_stop_train(rawInputs, rawOutputs, percentageSplit, numpySeed):
    if rawInputs is None or len(rawInputs) == 0:
        raise ValueError("Cannot train with no predefined inputs")
    if rawOutputs is None or len(rawOutputs) == 0:
        raise ValueError("Cannot train with no predefined outputs")
    if len(rawInputs) != len(rawOutputs):
        raise ValueError(f"The predefined inputs and outputs must have the same sizes\nFound len(inputs)={len(rawInputs)} len(outputs)={len(rawOutputs)}")
    if not isinstance(percentageSplit, (int, float)) or not (0.0 <= percentageSplit <= 1.0):
        raise ValueError(f"Expected a numeric value between 0 and 1, got {percentageSplit} instead")
    if not isinstance(numpySeed, int):
        raise ValueError(f"Expected integer value for numpy seed, got {numpySeed}")


def create_train_and_test_data(rawInputs, rawOutputs, percentageSplit=0.8, numpySeed=5):
    validate_or_stop_train(rawInputs, rawOutputs, percentageSplit, numpySeed)

    np.random.seed(numpySeed)
    total_samples = len(rawInputs)
    indexes = np.arange(total_samples)

    split_boundary = int(percentageSplit * total_samples)
    np.random.shuffle(indexes)

    train_indexes = indexes[:split_boundary]
    test_indexes = indexes[split_boundary:]

    trainInputs = [rawInputs[i] for i in train_indexes]
    trainOutputs = [rawOutputs[i] for i in train_indexes]

    testInputs = [rawInputs[i] for i in test_indexes]
    testOutputs = [rawOutputs[i] for i in test_indexes]

    return trainInputs, trainOutputs, testInputs, testOutputs

model_checkpoint = "t5-small"
tokenizer = T5Tokenizer.from_pretrained(model_checkpoint)
model = T5ForConditionalGeneration.from_pretrained(model_checkpoint)

args = Seq2SeqTrainingArguments(
    output_dir="./models/temp_checkpoints",
    learning_rate=2e-5,
    per_device_train_batch_size=8,
    weight_decay=0.01,
    save_total_limit=3,
    num_train_epochs=5,
    predict_with_generate=True,
    push_to_hub=False,
)

trainer = Seq2SeqTrainer(
                         model=model,
                         args=args,
                         train_dataset=None,
                         processing_class=tokenizer
)

formattedDataset = import_from_dataset("0x22almostEvil/multilingual-wikihow-qa-16k", pickSamples=50)
""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
for set in formattedDataset[:20]:
    print(f'Input:{set["input"]}')
    output = set["output"]
    scenes = output.split(" ###")
    for scene in range(len(scenes)):
        print(f"Scena {scene+1}:{scenes[scene]}")
    print("________________________")
""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""