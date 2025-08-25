from rest_framework import serializers
from .models import Exam, ExamResult

class ExamSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exam
        fields = "__all__"

class ExamResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExamResult
        fields = "__all__"

    def validate(self, data):
        exam = data.get("exam") or self.instance.exam
        if data.get("score", 0) > exam.max_score:
            raise serializers.ValidationError("Score cannot exceed max_score")
        return data

    def create(self, validated_data):
        exam = validated_data["exam"]
        score = validated_data["score"]
        validated_data["grade"] = self.compute_grade(exam.max_score, score)
        return super().create(validated_data)

    def update(self, instance, validated_data):
        exam = validated_data.get("exam", instance.exam)
        score = validated_data.get("score", instance.score)
        validated_data["grade"] = self.compute_grade(exam.max_score, score)
        return super().update(instance, validated_data)

    @staticmethod
    def compute_grade(max_score, score):
        pct = (score / max_score) * 100 if max_score else 0
        if pct >= 86: return "A"
        if pct >= 71: return "B"
        if pct >= 56: return "C"
        if pct >= 41: return "D"
        return "F"
