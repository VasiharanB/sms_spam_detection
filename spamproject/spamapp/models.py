from django.db import models

class ScanHistory(models.Model):

    message = models.TextField()

    prediction = models.CharField(max_length=10)

    confidence = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.message[:50]

class Feedback(models.Model):

    message = models.TextField()

    correct_label = models.CharField(max_length=10)

    created_at = models.DateTimeField(auto_now_add=True)