from django.shortcuts import render
import joblib
import os
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import ScanHistory, Feedback
from django.db.models import Count
from datetime import datetime, timedelta
from collections import Counter
import re
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from .bert_model import bert_predict

# Load trained model
MODEL_PATH = os.path.join(os.path.dirname(__file__), "ml_model", "spam_model.pkl")
model = joblib.load(MODEL_PATH)

def index(request):

    prediction = None
    confidence = None

    if request.method == "POST":

        message = request.POST.get("message")

        if message:

            # ML prediction
            result = model.predict([message])[0]

            # decision score
            score = model.decision_function([message])[0]
            confidence = round(abs(score) * 100, 2)

            if result == "spam":
                prediction = "Spam ❌"
            else:
                prediction = "Not Spam ✅"

    return render(request, "index.html", {
        "prediction": prediction,
        "confidence": confidence
    })


@csrf_exempt
def predict(request):

    if request.method == "POST":

        data = json.loads(request.body)

        message = data["message"]

        # SVM prediction
        svm_result = model.predict([message])[0]

        # BERT prediction
        bert_result, bert_score = bert_predict(message)

        # Hybrid decision
        if svm_result == "spam" or bert_result == "spam":
            result = "spam"
        else:
            result = "ham"

        prob = model.predict_proba([message])[0]

        spam_prob = round(prob[1]*100, 2)
        ham_prob = round(prob[0]*100, 2)

        confidence = round(max(spam_prob, ham_prob), 2)

        spam_score = int(spam_prob)

        # Save scan history
        ScanHistory.objects.create(
            message=message,
            prediction=result,
            confidence=confidence
        )

        return JsonResponse({
            "prediction": result,
            "confidence": confidence,
            "spam_score": spam_score,
            "bert_prediction": bert_result,
            "bert_confidence": bert_score
        })
from django.db.models import Count

def dashboard(request):

    scans = ScanHistory.objects.all().order_by('-created_at')[:10]

    total_scans = ScanHistory.objects.count()

    spam_count = ScanHistory.objects.filter(prediction="spam").count()

    ham_count = ScanHistory.objects.filter(prediction="ham").count()

    if total_scans > 0:
        spam_rate = round((spam_count / total_scans) * 100)
    else:
        spam_rate = 0


    # -------------------------
    # DAILY SCAN ACTIVITY
    # -------------------------

    last_7_days = []
    safe_counts = []
    spam_counts = []

    for i in range(6, -1, -1):

        day = datetime.now() - timedelta(days=i)

        start = datetime(day.year, day.month, day.day)
        end = start + timedelta(days=1)

        safe = ScanHistory.objects.filter(
            created_at__range=(start, end),
            prediction="ham"
        ).count()

        spam = ScanHistory.objects.filter(
            created_at__range=(start, end),
            prediction="spam"
        ).count()

        last_7_days.append(day.strftime("%b %d"))
        safe_counts.append(safe)
        spam_counts.append(spam)


    # -------------------------
    # TOP SPAM KEYWORDS
    # -------------------------

    spam_messages = ScanHistory.objects.filter(prediction="spam")

    words = []

    for msg in spam_messages:
        cleaned = re.sub(r'[^a-zA-Z ]', '', msg.message.lower())
        words.extend(cleaned.split())

    stop_words = ["the","is","a","to","for","now","your","you","and","on","in","of"]

    filtered_words = [w for w in words if w not in stop_words and len(w) > 3]

    keyword_counts = Counter(filtered_words)

    top_keywords = keyword_counts.most_common(10)


    context = {
        "total_scans": total_scans,
        "spam_count": spam_count,
        "ham_count": ham_count,
        "spam_rate": spam_rate,
        "recent_scans": scans,
        "days": last_7_days,
        "safe_counts": safe_counts,
        "spam_counts": spam_counts,
        "top_keywords": top_keywords
    }

    return render(request, "dashboard.html", context)

def download_report(request):

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="spam_report.pdf"'

    p = canvas.Canvas(response)

    scans = ScanHistory.objects.all().order_by('-created_at')[:20]

    total_scans = ScanHistory.objects.count()
    spam_count = ScanHistory.objects.filter(prediction="spam").count()
    ham_count = ScanHistory.objects.filter(prediction="ham").count()

    p.setFont("Helvetica-Bold",16)
    p.drawString(200,800,"SMS Spam Detection Report")

    p.setFont("Helvetica",12)

    p.drawString(50,760,f"Total Messages Scanned: {total_scans}")
    p.drawString(50,740,f"Spam Messages: {spam_count}")
    p.drawString(50,720,f"Safe Messages: {ham_count}")

    y = 680

    p.drawString(50,y,"Recent Scan History:")
    y -= 20

    for scan in scans:

        clean_msg = scan.message.replace("\n"," ").replace("\r"," ")
        text = f"{clean_msg[:40]}... -> {scan.prediction.upper()} ({round(scan.confidence,2)}%)"

        p.drawString(50,y,text)

        y -= 20

        if y < 100:
            p.showPage()
            y = 800

    p.save()

    return response


@csrf_exempt
def feedback(request):

    if request.method == "POST":

        data = json.loads(request.body)

        message = data["message"]

        label = data["label"]

        Feedback.objects.create(
            message=message,
            correct_label=label
        )

        return JsonResponse({"status":"saved"})