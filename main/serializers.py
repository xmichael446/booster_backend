from rest_framework import serializers
from .models import Student, HometaskEntry


class HometaskEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = HometaskEntry
        fields = ["id", "points", "created_at"]


class LeaderBoardSerializer(serializers.ModelSerializer):
    points = serializers.SerializerMethodField(read_only=True)
    rank = serializers.IntegerField(read_only=True)

    class Meta:
        model = Student
        fields = ["id", "name", "access_code", "points", "rank"]

    def get_points(self, obj):
        # prefer annotated points_sum if present, else use property
        return getattr(obj, "points_sum", None) or obj.total_points

class StudentPointsSerializer(serializers.ModelSerializer):
    points = serializers.SerializerMethodField(read_only=True)
    rank = serializers.IntegerField(read_only=True)
    hometask_entries = HometaskEntrySerializer(many=True, read_only=True)

    class Meta:
        model = Student
        fields = ["id", "name", "access_code", "points", "rank", "hometask_entries"]

    def get_points(self, obj):
        # Prefer annotated value if present, fallback to property
        return getattr(obj, "points_sum", None) or obj.total_pointstotal_points