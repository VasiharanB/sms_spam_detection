from transformers import pipeline

# load pretrained spam detection model
bert_classifier = pipeline(
    "text-classification",
    model="mrm8488/bert-tiny-finetuned-sms-spam-detection"
)

def bert_predict(message):

    result = bert_classifier(message)[0]

    label = result["label"].lower()
    score = round(result["score"] * 100, 2)

    if "spam" in label:
        prediction = "spam"
    else:
        prediction = "ham"

    return prediction, score